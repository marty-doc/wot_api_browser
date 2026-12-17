# grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model runtime API

- Module: grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:17Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BaseNameEnum", 
    "Enum", 
    "GrinchBaseCaptureModel", 
    "GrinchCapturablePointMarkerModel", 
    "TeamColorEnum", 
    "ViewModel"
  ]
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.BaseNameEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getActivePlayers", 
    "getCapturePercentage", 
    "getCapturingTeamColor", 
    "getEstSecondsLeft", 
    "getIsContestedByEnemy", 
    "getIsContestedByTurret", 
    "getMarkerType", 
    "getName", 
    "getOwnerTeamColor", 
    "marker", 
    "setActivePlayers", 
    "setCapturePercentage", 
    "setCapturingTeamColor", 
    "setEstSecondsLeft", 
    "setIsContestedByEnemy", 
    "setIsContestedByTurret", 
    "setName", 
    "setOwnerTeamColor"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getActivePlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getCapturePercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getCapturingTeamColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getEstSecondsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getIsContestedByEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getIsContestedByTurret

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getMarkerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getOwnerTeamColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.marker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel"
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setActivePlayers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setCapturePercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setCapturingTeamColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setEstSecondsLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setIsContestedByEnemy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setIsContestedByTurret

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setOwnerTeamColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_base_capture_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsVisible", 
    "getPosx", 
    "getPosy", 
    "setIsVisible", 
    "setPosx", 
    "setPosy"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_capturable_point_marker_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_capturable_point_marker_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.getPosx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_capturable_point_marker_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.getPosy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_capturable_point_marker_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_capturable_point_marker_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.setPosx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_capturable_point_marker_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.setPosy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_capturable_point_marker_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.TeamColorEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BLUE", 
    "MAGENTA", 
    "NEUTRAL", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.BaseNameEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.Enum — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.Enum._convert (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel._initialize (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getActivePlayers (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getCapturePercentage (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getCapturingTeamColor (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getEstSecondsLeft (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getIsContestedByEnemy (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getIsContestedByTurret (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getMarkerType (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getName (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.getOwnerTeamColor (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setActivePlayers (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setCapturePercentage (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setCapturingTeamColor (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setEstSecondsLeft (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setIsContestedByEnemy (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setIsContestedByTurret (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setName (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.setOwnerTeamColor (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — DECLARES_PROPERTY → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel.marker (Runtime property descriptor)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchBaseCaptureModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel._initialize (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.getIsVisible (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.getPosx (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.getPosy (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.setIsVisible (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.setPosx (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel.setPosy (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.GrinchCapturablePointMarkerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.TeamColorEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addArrayProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addBoolProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addCommand (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addMapProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addNumberProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addRealProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addResourceProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addStringProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._addViewProperty (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getArray (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getBool (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getMap (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getNumber (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getReal (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getResource (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getString (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getValue (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getView (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._getViewModel (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._initialize (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setArray (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setBool (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setMap (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setNumber (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setReal (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setResource (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setString (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setValue (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setView (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel._setViewModel (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.commit (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.hold (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.rollback (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — DECLARES_METHOD → grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel.transaction (Runtime class dictionary)
- grinch.gui.impl.gen.view_models.views.battle.grinch_base_capture_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:17Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 70 relationships.
