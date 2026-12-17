# gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:10Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IItemsCache", 
    "R", 
    "SpecializationWotPlusTooltip", 
    "SpecializationWotPlusTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "vehicleCD", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/specialization_wot_plus_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVehicleType", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/specialization_wot_plus_tooltip_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/specialization_wot_plus_tooltip_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings", 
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

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:10Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 40 relationships.
