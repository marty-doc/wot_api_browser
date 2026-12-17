# arena_component_system.client_arena_component_assembler runtime API

- Module: arena_component_system.client_arena_component_assembler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:23Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### arena_component_system.client_arena_component_assembler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 5, 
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
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "componentSystem", 
      "name", 
      "componentClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponents

- Kind: method
- Signature: (componentSystem, componentsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "componentSystem", 
      "componentsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.assembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.disassembleComponents

- Kind: method
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.addSyncDataObjectCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem", 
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
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem", 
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
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.removeSyncDataObjectCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem", 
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
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem", 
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
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.client_arena_component_assembler.createComponentSystem

- Kind: function
- Signature: (arena, bonusType, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "arena", 
      "bonusType", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.destroyComponentSystem

- Kind: function
- Signature: (componentSystem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentSystem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_assembler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.getDefaultComponents

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_type_specific_components.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_assembler.viewitems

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

- 2026-12-17T11:47:23Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 14 relationships.
