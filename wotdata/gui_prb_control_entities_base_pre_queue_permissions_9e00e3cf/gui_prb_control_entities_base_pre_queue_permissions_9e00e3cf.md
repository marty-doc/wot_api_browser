# gui.prb_control.entities.base.pre_queue.permissions runtime API

- Module: gui.prb_control.entities.base.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:46Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IPrbPermissions", 
    "PreQueuePermissions"
  ]
}

### gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.hasSquadArrow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions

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

### gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
}

### gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.permissions.IPrbPermissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:46Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
