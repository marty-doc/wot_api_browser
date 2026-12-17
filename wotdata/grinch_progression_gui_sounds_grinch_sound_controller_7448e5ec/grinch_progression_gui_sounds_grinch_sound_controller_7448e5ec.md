# grinch_progression.gui.sounds.grinch_sound_controller runtime API

- Module: grinch_progression.gui.sounds.grinch_sound_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:21Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### grinch_progression.gui.sounds.grinch_sound_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_SOUND_REMAPPING", 
    "GrinchSoundController", 
    "IGrinchSoundController", 
    "WWISE", 
    "absolute_import"
  ]
}

### grinch_progression.gui.sounds.grinch_sound_controller.GRINCH_SOUND_REMAPPING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onAccountBecomePlayer"
  ], 
  "bases": [
    "grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController"
  ]
}

### grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/sounds/grinch_sound_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.sounds.grinch_sound_controller.IGrinchSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController — DECLARES_METHOD → grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController — INHERITS → grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController (Runtime class __bases__)
- grinch_progression.gui.sounds.grinch_sound_controller.IGrinchSoundController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.sounds.grinch_sound_controller — IMPORTS → WWISE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:21Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
