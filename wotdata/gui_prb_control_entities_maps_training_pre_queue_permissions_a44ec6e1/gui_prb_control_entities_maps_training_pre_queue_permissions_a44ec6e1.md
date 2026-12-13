# gui.prb_control.entities.maps_training.pre_queue.permissions runtime API

- Module: gui.prb_control.entities.maps_training.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:55Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.maps_training.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MapsTrainingPermissions", 
    "PreQueuePermissions"
  ]
}

### gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions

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

### gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions"
}

### gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions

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

### gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions"
}

### gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:55Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
