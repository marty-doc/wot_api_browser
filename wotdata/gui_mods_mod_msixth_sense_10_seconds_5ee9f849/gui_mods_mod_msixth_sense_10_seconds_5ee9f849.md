# gui.mods.mod_msixth_sense_10_seconds runtime API

- Module: gui.mods.mod_msixth_sense_10_seconds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:00Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.mods.mod_msixth_sense_10_seconds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "LAMP_DURATION", 
    "SixthSenseIndicator", 
    "_cancel_lamp_timer", 
    "_original_dispose", 
    "_original_toggle", 
    "new_sixth_sense_dispose", 
    "new_sixth_sense_toggle", 
    "weakref"
  ]
}

### gui.mods.mod_msixth_sense_10_seconds.LAMP_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SixthSenseIndicator__onVehicleControlling", 
    "_SixthSenseIndicator__setBound", 
    "_SixthSenseIndicator__updateBinding", 
    "_dispose", 
    "_isSixthSenseEnabled", 
    "_populate", 
    "_sixthSense10sOriginalDispose", 
    "_sixthSense10sOriginalToggle", 
    "_sixthSenseToggle", 
    "getIndicatorTogglesByType", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__setBound

- Kind: method
- Signature: (self, shouldBind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shouldBind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__updateBinding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._isSixthSenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalDispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalToggle

- Kind: method
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSenseToggle

- Kind: method
- Signature: (self, is_visible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "is_visible", 
      "force"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds._cancel_lamp_timer

- Kind: function
- Signature: (indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "indicator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds._original_dispose

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds._original_toggle

- Kind: function
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.new_sixth_sense_dispose

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_msixth_sense_10_seconds.new_sixth_sense_toggle

- Kind: function
- Signature: (self, is_visible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "is_visible", 
      "force"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 34, 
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

- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__setBound (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__updateBinding (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._dispose (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._isSixthSenseEnabled (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._populate (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalDispose (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalToggle (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSenseToggle (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — DECLARES_METHOD → gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — INHERITS → gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.mods.mod_msixth_sense_10_seconds — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_msixth_sense_10_seconds — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:00Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
