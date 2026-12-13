# arena_component_system.client_arena_component_assembler runtime API

- Module: arena_component_system.client_arena_component_assembler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:28Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### arena_component_system.client_arena_component_assembler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ClientArenaComponentAssembler", 
    "ClientArenaComponentSystem", 
    "LOG_WARNING", 
    "absolute_import", 
    "createComponentSystem", 
    "destroyComponentSystem", 
    "getDefaultComponents", 
    "viewitems"
  ]
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_addArenaComponent", 
    "_addArenaComponents", 
    "_assembleBonusCapsComponents", 
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponent

- Kind: method
- Signature: (componentSystem, name, componentClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponents

- Kind: method
- Signature: (componentSystem, componentsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClientArenaComponentSystem__onFullSyncObjectReceived", 
    "_ClientArenaComponentSystem__onSyncObjectUpdateReceived", 
    "addSyncDataObjectCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataObjectCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.addSyncDataObjectCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.removeSyncDataObjectCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### arena_component_system.client_arena_component_assembler.createComponentSystem

- Kind: function
- Signature: (arena, bonusType, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### arena_component_system.client_arena_component_assembler.destroyComponentSystem

- Kind: function
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### arena_component_system.client_arena_component_assembler.getDefaultComponents

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### arena_component_system.client_arena_component_assembler.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponents (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.addSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.removeSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.update (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:28Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 14 relationships.
