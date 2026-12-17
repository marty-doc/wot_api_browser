# arena_component_system.destructible_entity_component runtime API

- Module: arena_component_system.destructible_entity_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:24Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### arena_component_system.destructible_entity_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ClientArenaComponent", 
    "DestructibleEntitiesComponent", 
    "Event", 
    "absolute_import", 
    "division", 
    "viewitems", 
    "viewvalues"
  ]
}

### arena_component_system.destructible_entity_component.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### arena_component_system.destructible_entity_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addDestructibleEntity", 
    "destroy", 
    "destructibleEntities", 
    "getDestroyedEntityIds", 
    "getDestructibleEntity", 
    "getDestructibleEntityAndDestructibleIDByEntityID", 
    "getNearestDestructibleEntityID", 
    "getNumDestroyedEntities", 
    "getNumDestructibleEntities", 
    "getTotalRemainingHealthPercentage", 
    "removeDestructibleEntity", 
    "updateDestructibleEntityActiveState", 
    "updateDestructibleEntityDestructionState", 
    "updateDestructibleEntityFeedback", 
    "updateDestructibleEntityHealth"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.addDestructibleEntity

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destructibleEntities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestroyedEntityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntity

- Kind: method
- Signature: (self, destId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNearestDestructibleEntityID

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestroyedEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestructibleEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.removeDestructibleEntity

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityActiveState

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState

- Kind: method
- Signature: (self, destEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destEntity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityFeedback

- Kind: method
- Signature: (self, destEntity, eventID, gunInstallationIndex, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "destEntity", 
      "eventID", 
      "gunInstallationIndex", 
      "damage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityHealth

- Kind: method
- Signature: (self, destEntity, newHealth, attackerID, attackReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "destEntity", 
      "newHealth", 
      "attackerID", 
      "attackReason", 
      "hitFlags"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/destructible_entity_component.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.destructible_entity_component.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### arena_component_system.destructible_entity_component.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.destructible_entity_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.addDestructibleEntity (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destroy (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestroyedEntityIds (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntity (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNearestDestructibleEntityID (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestroyedEntities (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestructibleEntities (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.removeDestructibleEntity (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityActiveState (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityFeedback (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_METHOD → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityHealth (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — DECLARES_PROPERTY → arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destructibleEntities (Runtime property descriptor)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.destructible_entity_component — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:24Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 23 relationships.
