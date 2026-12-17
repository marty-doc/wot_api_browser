# battle_royale.gui.prb_control.storages.battle_royale_storage runtime API

- Module: battle_royale.gui.prb_control.storages.battle_royale_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:10Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.storages.battle_royale_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleRoyaleStorage", 
    "SessionStorage", 
    "absolute_import"
  ]
}

### battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_determineSelection"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/storages/battle_royale_storage.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage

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

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage", 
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

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage", 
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

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage", 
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

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage", 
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

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage", 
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

### battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage", 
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

- battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage — DECLARES_METHOD → battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage._determineSelection (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.BattleRoyaleStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage — DECLARES_METHOD → battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage._determineSelection (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage — DECLARES_METHOD → battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.clear (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage — DECLARES_METHOD → battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage — DECLARES_METHOD → battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage — DECLARES_METHOD → battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.release (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage — DECLARES_METHOD → battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage.suspend (Runtime class dictionary)
- battle_royale.gui.prb_control.storages.battle_royale_storage.SessionStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:10Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
