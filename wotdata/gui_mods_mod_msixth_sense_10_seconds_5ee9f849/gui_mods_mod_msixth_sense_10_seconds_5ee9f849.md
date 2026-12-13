# gui.mods.mod_msixth_sense_10_seconds runtime API

- Module: gui.mods.mod_msixth_sense_10_seconds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:31Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.mods.mod_msixth_sense_10_seconds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 14, 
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
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__setBound

- Kind: method
- Signature: (self, shouldBind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._SixthSenseIndicator__updateBinding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._isSixthSenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalDispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSense10sOriginalToggle

- Kind: method
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator._sixthSenseToggle

- Kind: method
- Signature: (self, is_visible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_msixth_sense_10_seconds.SixthSenseIndicator"
}

### gui.mods.mod_msixth_sense_10_seconds._cancel_lamp_timer

- Kind: function
- Signature: (indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_msixth_sense_10_seconds._original_dispose

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_msixth_sense_10_seconds._original_toggle

- Kind: function
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_msixth_sense_10_seconds.new_sixth_sense_dispose

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_msixth_sense_10_seconds.new_sixth_sense_toggle

- Kind: function
- Signature: (self, is_visible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:25:31Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
