# comp7_core.gui.impl.lobby.no_vehicles_screen runtime API

- Module: comp7_core.gui.impl.lobby.no_vehicles_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:36Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.no_vehicles_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "IGlobalListener", 
    "NoVehiclesScreen", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "comp7_core_model_helpers", 
    "createTooltipData", 
    "showHangar"
  ]
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_NoVehiclesScreen__addListeners", 
    "_NoVehiclesScreen__onClose", 
    "_NoVehiclesScreen__onModeConfigChanged", 
    "_NoVehiclesScreen__onPollServerTime", 
    "_NoVehiclesScreen__onStatusUpdated", 
    "_NoVehiclesScreen__removeListeners", 
    "_NoVehiclesScreen__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_finalize", 
    "_getEvents", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._errorReasonClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings", 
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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.createTooltipData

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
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

- comp7_core.gui.impl.lobby.no_vehicles_screen.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._getEvents (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags.getViewType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.clear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.flags (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.layoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.model (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.proxy (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen — IMPORTS → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:36Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 59 relationships.
