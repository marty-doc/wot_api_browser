# StateMachineNetworkSync runtime API

- Module: StateMachineNetworkSync
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:51Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### StateMachineNetworkSync

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CGF", 
    "ReplicableDynamicScriptComponent", 
    "StateMachineComponent", 
    "StateMachineNetworkSync", 
    "StateMachineNetworkSyncSystem", 
    "absolute_import", 
    "registerReplicableComponent"
  ]
}

### StateMachineNetworkSync.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### StateMachineNetworkSync.StateMachineComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "activeStateIndex", 
    "replicatedActiveStateIndex"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### StateMachineNetworkSync.StateMachineComponent.activeStateIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StateMachineNetworkSync.StateMachineComponent"
}

### StateMachineNetworkSync.StateMachineComponent.replicatedActiveStateIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StateMachineNetworkSync.StateMachineComponent"
}

### StateMachineNetworkSync.StateMachineNetworkSync

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "editorTitle"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### StateMachineNetworkSync.StateMachineNetworkSyncSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "StateMachineIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### StateMachineNetworkSync.StateMachineNetworkSyncSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StateMachineNetworkSync.StateMachineNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StateMachineNetworkSync.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StateMachineNetworkSync.registerReplicableComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 136, 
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

- StateMachineNetworkSync.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- StateMachineNetworkSync.StateMachineComponent — DECLARES_PROPERTY → StateMachineNetworkSync.StateMachineComponent.activeStateIndex (Runtime property descriptor)
- StateMachineNetworkSync.StateMachineComponent — DECLARES_PROPERTY → StateMachineNetworkSync.StateMachineComponent.replicatedActiveStateIndex (Runtime property descriptor)
- StateMachineNetworkSync.StateMachineComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- StateMachineNetworkSync.StateMachineNetworkSyncSystem — DECLARES_METHOD → StateMachineNetworkSync.StateMachineNetworkSyncSystem.update (Runtime class dictionary)
- StateMachineNetworkSync.StateMachineNetworkSyncSystem — INHERITS → CGF.System (Runtime class __bases__)
- StateMachineNetworkSync.StateMachineNetworkSync — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StateMachineNetworkSync — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:51Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
