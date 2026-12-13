# gui.prb_control.storages.tournament_storage runtime API

- Module: gui.prb_control.storages.tournament_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:06Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.prb_control.storages.tournament_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LocalStorage", 
    "TournamentStorage"
  ]
}

### gui.prb_control.storages.tournament_storage.LocalStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "fini", 
    "init", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.storages.tournament_storage.LocalStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.LocalStorage.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.LocalStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.LocalStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.LocalStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.LocalStorage.release

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.LocalStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.LocalStorage.swap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.LocalStorage"
}

### gui.prb_control.storages.tournament_storage.TournamentStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_animationIdx", 
    "clear", 
    "fini", 
    "getActiveAnimationIdx", 
    "setActiveAnimationIdx", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.tournament_storage.TournamentStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

### gui.prb_control.storages.tournament_storage.TournamentStorage.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

### gui.prb_control.storages.tournament_storage.TournamentStorage.getActiveAnimationIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

### gui.prb_control.storages.tournament_storage.TournamentStorage.setActiveAnimationIdx

- Kind: method
- Signature: (self, animIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

### gui.prb_control.storages.tournament_storage.TournamentStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.tournament_storage.TournamentStorage"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.release (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.LocalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.tournament_storage.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.TournamentStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.TournamentStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.TournamentStorage.getActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.TournamentStorage.setActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage — DECLARES_METHOD → gui.prb_control.storages.tournament_storage.TournamentStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.tournament_storage.TournamentStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:06Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
