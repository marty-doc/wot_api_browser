# frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter runtime API

- Module: frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:23Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FLVehiclesStatisticsPresenter", 
    "VehiclesStatisticsPresenter", 
    "absolute_import", 
    "typing"
  ]
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter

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
    "_getDailyXPFactor", 
    "_getMaxBpScore"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicles_statistics_presenter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter._getMaxBpScore

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/fl_vehicles_statistics_presenter.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_VehiclesStatisticsPresenter__battlePass", 
    "_VehiclesStatisticsPresenter__convertToStatisticsModel", 
    "_VehiclesStatisticsPresenter__fillVehicles", 
    "_VehiclesStatisticsPresenter__getVehicleStatus", 
    "_VehiclesStatisticsPresenter__isVehicleProBoosted", 
    "_VehiclesStatisticsPresenter__itemsCache", 
    "_VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated", 
    "_VehiclesStatisticsPresenter__onPlatoonMembersUpdate", 
    "_VehiclesStatisticsPresenter__onPrbSwitch", 
    "_VehiclesStatisticsPresenter__onRestBonusUpdated", 
    "_VehiclesStatisticsPresenter__onUpdateVehicles", 
    "_VehiclesStatisticsPresenter__onVehicleClientStateChanged", 
    "_VehiclesStatisticsPresenter__onWotPlusDataChanged", 
    "_VehiclesStatisticsPresenter__platoonCtrl", 
    "_VehiclesStatisticsPresenter__rentalsCtrl", 
    "_VehiclesStatisticsPresenter__restBonusCtrl", 
    "_VehiclesStatisticsPresenter__updateVehicles", 
    "_VehiclesStatisticsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getDailyXPFactor", 
    "_getEvents", 
    "_getMaxBpScore", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel

- Kind: method
- Signature: (self, vehicle, accountRandomStats, prestigeLevel, isProBoosted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "accountRandomStats", 
      "prestigeLevel", 
      "isProBoosted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Kind: method
- Signature: (self, updates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._getMaxBpScore

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.FLVehiclesStatisticsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter.VehiclesStatisticsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.fl_vehicles_statistics_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:23Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 24 relationships.
