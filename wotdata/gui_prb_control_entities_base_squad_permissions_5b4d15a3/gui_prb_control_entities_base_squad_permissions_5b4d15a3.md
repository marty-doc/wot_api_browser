# gui.prb_control.entities.base.squad.permissions runtime API

- Module: gui.prb_control.entities.base.squad.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:47Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.squad.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SquadPermissions", 
    "UnitPermissions"
  ]
}

### gui.prb_control.entities.base.squad.permissions.SquadPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeLeadership", 
    "canExitFromQueue", 
    "canStealLeadership"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
  ]
}

### gui.prb_control.entities.base.squad.permissions.SquadPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.SquadPermissions"
}

### gui.prb_control.entities.base.squad.permissions.SquadPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.SquadPermissions"
}

### gui.prb_control.entities.base.squad.permissions.SquadPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.SquadPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.squad.permissions.SquadPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.SquadPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.SquadPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.SquadPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.SquadPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.SquadPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.SquadPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.UnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.squad.permissions.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:47Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
