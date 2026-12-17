# frontline.gui.prb_control.storages.frontline_storage runtime API

- Module: frontline.gui.prb_control.storages.frontline_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:40Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.storages.frontline_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FrontLineStorage", 
    "SessionStorage", 
    "absolute_import"
  ]
}

### frontline.gui.prb_control.storages.frontline_storage.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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

### frontline.gui.prb_control.storages.frontline_storage.FrontLineStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_GUI_TYPE"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### frontline.gui.prb_control.storages.frontline_storage.SessionStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### frontline.gui.prb_control.storages.frontline_storage.SessionStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.storages.frontline_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.storages.frontline_storage.SessionStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.storages.frontline_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.storages.frontline_storage.SessionStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.storages.frontline_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.storages.frontline_storage.SessionStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.storages.frontline_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.storages.frontline_storage.SessionStorage.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.storages.frontline_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.storages.frontline_storage.SessionStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.storages.frontline_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 63, 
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

- frontline.gui.prb_control.storages.frontline_storage.FrontLineStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- frontline.gui.prb_control.storages.frontline_storage.SessionStorage — DECLARES_METHOD → frontline.gui.prb_control.storages.frontline_storage.SessionStorage._determineSelection (Runtime class dictionary)
- frontline.gui.prb_control.storages.frontline_storage.SessionStorage — DECLARES_METHOD → frontline.gui.prb_control.storages.frontline_storage.SessionStorage.clear (Runtime class dictionary)
- frontline.gui.prb_control.storages.frontline_storage.SessionStorage — DECLARES_METHOD → frontline.gui.prb_control.storages.frontline_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- frontline.gui.prb_control.storages.frontline_storage.SessionStorage — DECLARES_METHOD → frontline.gui.prb_control.storages.frontline_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- frontline.gui.prb_control.storages.frontline_storage.SessionStorage — DECLARES_METHOD → frontline.gui.prb_control.storages.frontline_storage.SessionStorage.release (Runtime class dictionary)
- frontline.gui.prb_control.storages.frontline_storage.SessionStorage — DECLARES_METHOD → frontline.gui.prb_control.storages.frontline_storage.SessionStorage.suspend (Runtime class dictionary)
- frontline.gui.prb_control.storages.frontline_storage.SessionStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:40Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
