# gui.sounds.sound_systems runtime API

- Module: gui.sounds.sound_systems
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:08Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.sounds.sound_systems

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "WWISE", 
    "getCurrentSoundSystem", 
    "no_system", 
    "wwise_system"
  ]
}

### gui.sounds.sound_systems.getCurrentSoundSystem

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sound_systems/__init__.py", 
    "first_line": 9, 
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

- gui.sounds.sound_systems — IMPORTS → WWISE (Runtime module namespace reference)
- gui.sounds.sound_systems — IMPORTS → gui.sounds.sound_systems.no_system (Runtime module namespace reference)
- gui.sounds.sound_systems — IMPORTS → gui.sounds.sound_systems.wwise_system (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:08Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
