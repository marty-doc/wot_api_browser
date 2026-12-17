# gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base runtime API

- Module: gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:54Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IItemsCache", 
    "SubModelPresenter", 
    "SubPresenterBase", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache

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

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SubPresenterBase__vhCtx", 
    "_itemsCache", 
    "currentVehicle", 
    "initialize", 
    "setVehicleHubCtx", 
    "vehicleHubCtx"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.currentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.initialize

- Kind: method
- Signature: (self, vhCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/sub_presenter_base.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.setVehicleHubCtx

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/sub_presenter_base.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.vehicleHubCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.currentVehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase.vehicleHubCtx (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:54Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 29 relationships.
