# comp7.gui.battle_control.arena_info.arena_descrs runtime API

- Module: comp7.gui.battle_control.arena_info.arena_descrs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:20Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### comp7.gui.battle_control.arena_info.arena_descrs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ArenaDescriptionWithInvitation", 
    "Comp7BattlesDescription", 
    "R", 
    "absolute_import", 
    "backport"
  ]
}

### comp7.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### comp7.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_descrs.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.arena_info.arena_descrs.Comp7BattlesDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getBattleTypeIconPath"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
  ]
}

### comp7.gui.battle_control.arena_info.arena_descrs.Comp7BattlesDescription.getBattleTypeIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.arena_info.arena_descrs.Comp7BattlesDescription", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizeFolder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "c_136x136"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/arena_info/arena_descrs.py", 
    "first_line": 10, 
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

- comp7.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — DECLARES_METHOD → comp7.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled (Runtime class dictionary)
- comp7.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- comp7.gui.battle_control.arena_info.arena_descrs.Comp7BattlesDescription — DECLARES_METHOD → comp7.gui.battle_control.arena_info.arena_descrs.Comp7BattlesDescription.getBattleTypeIconPath (Runtime class dictionary)
- comp7.gui.battle_control.arena_info.arena_descrs.Comp7BattlesDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation (Runtime class __bases__)
- comp7.gui.battle_control.arena_info.arena_descrs — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:20Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
