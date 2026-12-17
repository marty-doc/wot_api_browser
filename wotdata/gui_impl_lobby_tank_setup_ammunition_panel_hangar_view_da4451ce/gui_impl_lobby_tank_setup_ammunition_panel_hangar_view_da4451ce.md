# gui.impl.lobby.tank_setup.ammunition_panel.hangar_view runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_panel.hangar_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:23Z
- Symbols: 351
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AmmunitionPanelViewEvent", 
    "BaseAmmunitionPanelView", 
    "EVENT_BUS_SCOPE", 
    "HangarAmmunitionPanelView", 
    "ISettingsCore", 
    "ShellCounterMapping", 
    "TankSetupConstants", 
    "Vehicle", 
    "ViewStatus", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventBus", 
    "logging", 
    "showIntro", 
    "wg_async"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.AmmunitionPanelViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CLOSE_VIEW", 
    "SECTION_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_BaseAmmunitionPanelView__canChangeVehicle", 
    "_BaseAmmunitionPanelView__itemCacheChanged", 
    "_BaseAmmunitionPanelView__onVehicleChangeStarted", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_ammunitionPanel", 
    "_createAmmunitionPanel", 
    "_currentVehicleChanged", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getIsDisabled", 
    "_getIsReady", 
    "_hangarSpace", 
    "_initialize", 
    "_itemsCache", 
    "_onDequeued", 
    "_onLoaded", 
    "_onLoading", 
    "_onPanelSectionResized", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_updateView", 
    "_wasVehicleOnLoading", 
    "createContextMenu", 
    "createToolTip", 
    "destroy", 
    "onPanelSectionResized", 
    "onVehicleChanged", 
    "prbDispatcher", 
    "setHangarSwitchAnimState", 
    "setLastSlotAction", 
    "setPrbSwitching", 
    "update", 
    "vehItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__itemCacheChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._currentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsDisabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionResized

- Kind: method
- Signature: (self, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionSelected

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setHangarSwitchAnimState

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setPrbSwitching

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/base_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.vehItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HangarAmmunitionPanelView__onEscKeyDown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onChangeSetupIndex", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_settingsCore", 
    "_updateView", 
    "_updateViewModel", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onChangeSetupIndex

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onPanelSectionSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ShellCounterMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants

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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants", 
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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.g_currentVehicle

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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.showIntro

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.AmmunitionPanelViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__canChangeVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__itemCacheChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__onVehicleChangeStarted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._currentVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onDequeued (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionResized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.destroy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setHangarSwitchAnimState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setPrbSwitching (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.vehItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ShellCounterMapping — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:23Z | runtime_introspection | Read-only REPL inventory: 351 symbols and 350 relationships.
