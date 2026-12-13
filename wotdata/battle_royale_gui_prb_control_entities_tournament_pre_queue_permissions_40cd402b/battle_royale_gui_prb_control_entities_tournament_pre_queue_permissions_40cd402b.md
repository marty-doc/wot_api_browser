# battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions runtime API

- Module: battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:55Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleRoyaleTournamentPermissions", 
    "PreQueuePermissions", 
    "absolute_import"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:10Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
