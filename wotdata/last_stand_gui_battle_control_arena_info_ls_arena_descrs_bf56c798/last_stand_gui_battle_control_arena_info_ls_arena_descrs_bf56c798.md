# last_stand.gui.battle_control.arena_info.ls_arena_descrs runtime API

- Module: last_stand.gui.battle_control.arena_info.ls_arena_descrs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:07Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.arena_info.ls_arena_descrs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ArenaWithLabelDescription", 
    "BattleReplay", 
    "LSArenaDescription", 
    "absolute_import"
  ]
}

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFrameLabel", 
    "getLegacyFrameLabel"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
  ]
}

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_descrs.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_descrs.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getArenaBonusType", 
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/arena_info/ls_arena_descrs.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/arena_info/ls_arena_descrs.py", 
    "first_line": 8, 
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

- last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getFrameLabel (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.getArenaBonusType (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.isInvitationEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs — IMPORTS → BattleReplay (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:07Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
