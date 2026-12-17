# grinch.arena_components.GrinchVisualStateGOStorage runtime API

- Module: grinch.arena_components.GrinchVisualStateGOStorage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:52Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### grinch.arena_components.GrinchVisualStateGOStorage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ClientArenaComponent", 
    "GrinchVisualStateGOStorage", 
    "absolute_import"
  ]
}

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent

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

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent", 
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

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent", 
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

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent", 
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

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent", 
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

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent", 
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

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "retrieveGO", 
    "storeGO"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/arena_components/GrinchVisualStateGOStorage.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.retrieveGO

- Kind: method
- Signature: (self, vehicleGameObjectId, componentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleGameObjectId", 
      "componentName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/arena_components/GrinchVisualStateGOStorage.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.storeGO

- Kind: method
- Signature: (self, vehicleGameObjectId, componentName, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleGameObjectId", 
      "componentName", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/arena_components/GrinchVisualStateGOStorage.py", 
    "first_line": 19, 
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

- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.destroy (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.update (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.destroy (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.retrieveGO (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage — DECLARES_METHOD → grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.storeGO (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:52Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
