# story_mode.gui.battle_control.arena_descr runtime API

- Module: story_mode.gui.battle_control.arena_descr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:57Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.arena_descr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ArenaDescription", 
    "ArenaWithLabelDescription", 
    "absolute_import", 
    "settings"
  ]
}

### story_mode.gui.battle_control.arena_descr.ArenaDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getScreenIcon"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### story_mode.gui.battle_control.arena_descr.ArenaDescription.getScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.arena_descr.ArenaDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/arena_descr.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription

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

### story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription", 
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

### story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.battle_control.arena_descr.ArenaDescription — DECLARES_METHOD → story_mode.gui.battle_control.arena_descr.ArenaDescription.getScreenIcon (Runtime class dictionary)
- story_mode.gui.battle_control.arena_descr.ArenaDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription — DECLARES_METHOD → story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getFrameLabel (Runtime class dictionary)
- story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription — DECLARES_METHOD → story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getLegacyFrameLabel (Runtime class dictionary)
- story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- story_mode.gui.battle_control.arena_descr — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:57Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
