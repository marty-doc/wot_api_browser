# gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:32Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "VehicleCompareCommonViewMeta", 
    "VehicleCompareViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareCommonViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "closeView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareCommonViewMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareCommonViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareCommonViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_getVehiclesDPS", 
    "as_setParamsDeltaS", 
    "as_setVehicleParamsDataS", 
    "as_setVehiclesCountTextS", 
    "onCrewLevelChanged", 
    "onGoToHangarClick", 
    "onGoToPreviewClick", 
    "onParamDeltaRequested", 
    "onRemoveAllVehicles", 
    "onRemoveVehicle", 
    "onRevertVehicle", 
    "onSelectModulesClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_getVehiclesDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_setParamsDeltaS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_setVehicleParamsDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_setVehiclesCountTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onCrewLevelChanged

- Kind: method
- Signature: (self, index, crewLevelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "crewLevelID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onGoToHangarClick

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onGoToPreviewClick

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onParamDeltaRequested

- Kind: method
- Signature: (self, index, paramID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "paramID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onRemoveAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onRemoveVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onRevertVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onSelectModulesClick

- Kind: method
- Signature: (self, vehicleID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareViewMeta.py", 
    "first_line": 19, 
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

- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareCommonViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareCommonViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareCommonViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_getVehiclesDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_setParamsDeltaS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_setVehicleParamsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.as_setVehiclesCountTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onCrewLevelChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onGoToHangarClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onGoToPreviewClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onParamDeltaRequested (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onRemoveAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onRemoveVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onRevertVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta.onSelectModulesClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareViewMeta.VehicleCompareViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:32Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
