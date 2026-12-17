# comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter runtime API

- Module: comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:36Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Comp7CoreVehiclesInfoPresenter", 
    "VehiclesInfoPresenter", 
    "absolute_import", 
    "typing"
  ]
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/hangar/presenters/comp7_core_vehicles_info_presenter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter — INHERITS → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.VehiclesInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:36Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
