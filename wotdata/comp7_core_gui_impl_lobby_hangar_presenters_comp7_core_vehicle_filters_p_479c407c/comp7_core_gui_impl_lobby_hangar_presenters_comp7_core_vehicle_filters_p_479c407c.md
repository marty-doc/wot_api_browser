# comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter runtime API

- Module: comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:35Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Comp7CoreVehicleFiltersDataProvider", 
    "FILTER_KEYS", 
    "VehicleFiltersDataProvider", 
    "absolute_import", 
    "typing"
  ]
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.Comp7CoreVehicleFiltersDataProvider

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
    "_getBaseSpecialSection"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
  ]
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.Comp7CoreVehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/hangar/presenters/comp7_core_vehicle_filters_presenter.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.FILTER_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleFiltersDataProvider__convertSection", 
    "_VehicleFiltersDataProvider__convertToModel", 
    "_VehicleFiltersDataProvider__onCarouselSettingsChange", 
    "_VehicleFiltersDataProvider__onCarouselTypeChanged", 
    "_VehicleFiltersDataProvider__onResetFilter", 
    "_VehicleFiltersDataProvider__onSaveFilter", 
    "_VehicleFiltersDataProvider__settingsCore", 
    "_VehicleFiltersDataProvider__updateCarousel", 
    "_VehicleFiltersDataProvider__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_generateMappings", 
    "_getBaseSpecialSection", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Kind: method
- Signature: (self, sectionKey, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionKey", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._generateMappings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._getBaseSpecialSection

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.Comp7CoreVehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.Comp7CoreVehicleFiltersDataProvider — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider (Runtime class __bases__)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.FILTER_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter.VehicleFiltersDataProvider — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicle_filters_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:35Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
