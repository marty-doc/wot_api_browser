# gui.prb_control.storages.local_storage runtime API

- Module: gui.prb_control.storages.local_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:05Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.prb_control.storages.local_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "LocalStorage", 
    "QUEUE_TYPE", 
    "RecentPrbStorage", 
    "SessionStorage", 
    "collectCanSelectPrbEntity", 
    "createByAvatar"
  ]
}

### gui.prb_control.storages.local_storage.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.storages.local_storage.LocalStorage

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

### gui.prb_control.storages.local_storage.LocalStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.LocalStorage.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.LocalStorage.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.LocalStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.LocalStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.LocalStorage.release

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.LocalStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.LocalStorage.swap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.LocalStorage"
}

### gui.prb_control.storages.local_storage.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.storages.local_storage.RecentPrbStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_queueType", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "queueType"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.local_storage.RecentPrbStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

### gui.prb_control.storages.local_storage.RecentPrbStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

### gui.prb_control.storages.local_storage.RecentPrbStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

### gui.prb_control.storages.local_storage.RecentPrbStorage.queueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.storages.local_storage.RecentPrbStorage"
}

### gui.prb_control.storages.local_storage.SessionStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.storages.local_storage.SessionStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

### gui.prb_control.storages.local_storage.SessionStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

### gui.prb_control.storages.local_storage.SessionStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

### gui.prb_control.storages.local_storage.SessionStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

### gui.prb_control.storages.local_storage.SessionStorage.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

### gui.prb_control.storages.local_storage.SessionStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.storages.local_storage.SessionStorage"
}

### gui.prb_control.storages.local_storage.collectCanSelectPrbEntity

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.storages.local_storage.createByAvatar

- Kind: function
- Signature: (avatar=)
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

- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.release (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.local_storage.LocalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.local_storage.RecentPrbStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.RecentPrbStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.local_storage.RecentPrbStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.RecentPrbStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.local_storage.RecentPrbStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.RecentPrbStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.local_storage.RecentPrbStorage — DECLARES_PROPERTY → gui.prb_control.storages.local_storage.RecentPrbStorage.queueType (Runtime property descriptor)
- gui.prb_control.storages.local_storage.RecentPrbStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.local_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.SessionStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.SessionStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.SessionStorage.release (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage — DECLARES_METHOD → gui.prb_control.storages.local_storage.SessionStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.local_storage.SessionStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:05Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 21 relationships.
