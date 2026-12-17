# last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view runtime API

- Module: last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:02Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CarouselVehicleTooltipView", 
    "LSVehicleCarouselTooltipView", 
    "R", 
    "_logger", 
    "absolute_import", 
    "getLSVehicleStatus", 
    "logging"
  ]
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_CarouselVehicleTooltipView__getCurrentArenaBonusType", 
    "_CarouselVehicleTooltipView__prbEntity", 
    "_CarouselVehicleTooltipView__setEarnings", 
    "_CarouselVehicleTooltipView__setServiceRecords", 
    "_CarouselVehicleTooltipView__setStatistics", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battlePass", 
    "_getBpProgression", 
    "_getChildComponents", 
    "_getDailyXPFactor", 
    "_getIsBpEntityValid", 
    "_getVehicleStatus", 
    "_itemsCache", 
    "_onLoading", 
    "_restBonusCtrl", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView"
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setEarnings

- Kind: method
- Signature: (self, earningsModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "earningsModel", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setServiceRecords

- Kind: method
- Signature: (self, serviceRecordsModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "serviceRecordsModel", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setStatistics

- Kind: method
- Signature: (self, statisticsModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "statisticsModel", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getBpProgression

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getVehicleStatus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/carousel_vehicle_tooltip.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView"
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.LSVehicleCarouselTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getVehicleStatus"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
  ]
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.LSVehicleCarouselTooltipView._getVehicleStatus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.LSVehicleCarouselTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/ls_carousel_tooltip_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.getLSVehicleStatus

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
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.py", 
    "first_line": 214, 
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

- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__getCurrentArenaBonusType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setEarnings (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setServiceRecords (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setStatistics (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getBpProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getDailyXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getIsBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._getVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView._CarouselVehicleTooltipView__prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.CarouselVehicleTooltipView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.LSVehicleCarouselTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.LSVehicleCarouselTooltipView._getVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view.LSVehicleCarouselTooltipView — INHERITS → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.tooltips.ls_carousel_tooltip_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:02Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
