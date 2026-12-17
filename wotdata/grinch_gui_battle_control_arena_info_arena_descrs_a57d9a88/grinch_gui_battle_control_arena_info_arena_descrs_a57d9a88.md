# grinch.gui.battle_control.arena_info.arena_descrs runtime API

- Module: grinch.gui.battle_control.arena_info.arena_descrs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:04Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.arena_info.arena_descrs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ArenaWithLabelDescription", 
    "BattleReplay", 
    "GrinchArenaDescription", 
    "IGrinchController", 
    "absolute_import", 
    "dependency"
  ]
}

### grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription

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

### grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription", 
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

### grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription", 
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

### grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_grinchController", 
    "getScreenIcon", 
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription.getScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/arena_info/arena_descrs.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/arena_info/arena_descrs.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController"
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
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

- grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getFrameLabel (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription.getScreenIcon (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription.isInvitationEnabled (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.GrinchArenaDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_METHOD → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — DECLARES_PROPERTY → grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.battle_control.arena_info.arena_descrs.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.battle_control.arena_info.arena_descrs — IMPORTS → BattleReplay (Runtime module namespace reference)
- grinch.gui.battle_control.arena_info.arena_descrs — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:04Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 20 relationships.
