# comp7_light.gui.battle_control.arena_info.arena_descrs runtime API

- Module: comp7_light.gui.battle_control.arena_info.arena_descrs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:23Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### comp7_light.gui.battle_control.arena_info.arena_descrs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ArenaDescriptionWithInvitation", 
    "Comp7LightBattlesDescription", 
    "R", 
    "absolute_import", 
    "backport"
  ]
}

### comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

### comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
}

### comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getBattleTypeIconPath"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
  ]
}

### comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription.getBattleTypeIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — DECLARES_METHOD → comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription — DECLARES_METHOD → comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription.getBattleTypeIconPath (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription — INHERITS → gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_descrs — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:29Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
