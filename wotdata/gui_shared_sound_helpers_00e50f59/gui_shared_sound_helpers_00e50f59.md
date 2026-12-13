# gui.shared.sound_helpers runtime API

- Module: gui.shared.sound_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:31Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.shared.sound_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "SliderSoundEvents", 
    "SoundGroups", 
    "WWISE", 
    "absolute_import", 
    "division", 
    "playSliderUpdateSound"
  ]
}

### gui.shared.sound_helpers.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.sound_helpers.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

### gui.shared.sound_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

### gui.shared.sound_helpers.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

### gui.shared.sound_helpers.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

### gui.shared.sound_helpers.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

### gui.shared.sound_helpers.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

### gui.shared.sound_helpers.SliderSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RTPC_PROGRESS_BAR", 
    "SLIDER_SINGLE_MINUS", 
    "SLIDER_SINGLE_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.sound_helpers.playSliderUpdateSound

- Kind: function
- Signature: (oldCount, newCount, totalCount)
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

- gui.shared.sound_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.shared.sound_helpers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.shared.sound_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.shared.sound_helpers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.shared.sound_helpers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.shared.sound_helpers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER — DECLARES_METHOD → gui.shared.sound_helpers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.sound_helpers.SliderSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.sound_helpers — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.shared.sound_helpers — IMPORTS → WWISE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:31Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
