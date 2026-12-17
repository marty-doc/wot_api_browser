# frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view runtime API

- Module: frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:10Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "FLRespawnAmmunitionPanel", 
    "GROUPS_MAP", 
    "R", 
    "RespawnAmmunitionPanelView", 
    "RespawnAmmunitionPanelViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "showIngameMenu", 
    "typing"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel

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
    "_createAmmunitionGroupsController"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/ammunition_panel/ammunition_panel.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_RespawnAmmunitionPanelView__addListeners", 
    "_RespawnAmmunitionPanelView__ammunitionPanel", 
    "_RespawnAmmunitionPanelView__changeSetup", 
    "_RespawnAmmunitionPanelView__eventManager", 
    "_RespawnAmmunitionPanelView__onChangeSetupByButton", 
    "_RespawnAmmunitionPanelView__onEscKeyDown", 
    "_RespawnAmmunitionPanelView__removeListeners", 
    "_RespawnAmmunitionPanelView__setVehicleData", 
    "_RespawnAmmunitionPanelView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTip", 
    "onSwitchLayout", 
    "updateViewVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__changeSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hudGroupID", 
      "newLayoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onChangeSetupByButton

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onEscKeyDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__setVehicleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.updateViewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "fullUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVehicleInfoType", 
    "vehicleInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/respawn_ammunition_panel_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/respawn_ammunition_panel_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.showIngameMenu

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
    "filename": "scripts/client/gui/battle_control/event_dispatcher.py", 
    "first_line": 111, 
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

- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.clear (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.register (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager.hasAnyListener (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event.clear (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.FLRespawnAmmunitionPanel — INHERITS → gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel._initialize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.getVehicleInfoType (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel.vehicleInfo (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__addListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__changeSetup (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onChangeSetupByButton (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__removeListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__setVehicleData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._finalize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._initialize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoaded (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView._onLoading (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.createToolTip (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.updateViewVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView.viewModel (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.RespawnAmmunitionPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:10Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 54 relationships.
