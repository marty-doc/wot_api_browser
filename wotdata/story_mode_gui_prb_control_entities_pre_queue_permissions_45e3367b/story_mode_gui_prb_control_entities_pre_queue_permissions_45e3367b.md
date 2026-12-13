# story_mode.gui.prb_control.entities.pre_queue.permissions runtime API

- Module: story_mode.gui.prb_control.entities.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:38Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### story_mode.gui.prb_control.entities.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PreQueuePermissions", 
    "StoryModePermissions", 
    "absolute_import"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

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

### story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

### story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

### story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions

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

### story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions.canCreateSquad (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:38Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
