# gui.sounds runtime API

- Module: gui.sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:51Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ISoundsController", 
    "SoundManager", 
    "SoundsController", 
    "ViewSoundManager", 
    "abstract", 
    "ambients", 
    "epic_sound_constants", 
    "filters", 
    "getSoundsConfig", 
    "sound_constants", 
    "sound_systems", 
    "sound_utils", 
    "sounds_ctrl"
  ]
}

### gui.sounds.ISoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "disable", 
    "enable", 
    "fini", 
    "init", 
    "isEnabled", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ISoundsController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.ISoundsController.system

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ISoundsController"
}

### gui.sounds.SoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SoundsController__onPremiumChanged", 
    "_SoundsController__setAccountAttrs", 
    "disable", 
    "enable", 
    "fini", 
    "gameSession", 
    "init", 
    "isEnabled", 
    "itemsCache", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "skeletons.gui.sounds.ISoundsController"
  ]
}

### gui.sounds.SoundsController._SoundsController__onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController._SoundsController__setAccountAttrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.SoundsController.system

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.SoundsController"
}

### gui.sounds.getSoundsConfig

- Kind: function
- Signature: (manager)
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

- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.disable (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.enable (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.fini (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.init (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.isEnabled (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.setEnvForSpace (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.start (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_METHOD → gui.sounds.ISoundsController.stop (Runtime class dictionary)
- gui.sounds.ISoundsController — DECLARES_PROPERTY → gui.sounds.ISoundsController.system (Runtime property descriptor)
- gui.sounds.ISoundsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController._SoundsController__onPremiumChanged (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController._SoundsController__setAccountAttrs (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.disable (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.enable (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.fini (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.init (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.isEnabled (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.setEnvForSpace (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.start (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_METHOD → gui.sounds.SoundsController.stop (Runtime class dictionary)
- gui.sounds.SoundsController — DECLARES_PROPERTY → gui.sounds.SoundsController.system (Runtime property descriptor)
- gui.sounds.SoundsController — INHERITS → skeletons.gui.sounds.ISoundsController (Runtime class __bases__)
- gui.sounds — IMPORTS → gui.sounds.SoundManager (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.ViewSoundManager (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.abstract (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.ambients (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.epic_sound_constants (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.filters (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.sound_constants (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.sound_systems (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.sound_utils (Runtime module namespace reference)
- gui.sounds — IMPORTS → gui.sounds.sounds_ctrl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:51Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 32 relationships.
