# NetworkReplicationPointComponent runtime API

- Module: NetworkReplicationPointComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:25Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### NetworkReplicationPointComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "ClientReplicableDataSingleton", 
    "DynamicScriptComponent", 
    "NetworkReplicationPointComponent", 
    "ObjectCommand", 
    "ReplicationState", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### NetworkReplicationPointComponent.ClientReplicableDataSingleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "add", 
    "remove", 
    "update"
  ], 
  "bases": [
    "CGF.ISingleton"
  ]
}

### NetworkReplicationPointComponent.ClientReplicableDataSingleton.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf_network.ReplicationState) -> None


Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.ClientReplicableDataSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf_network.ReplicationState) -> None\n", 
    "kind": "native_callable"
  }
}

### NetworkReplicationPointComponent.ClientReplicableDataSingleton.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId) -> None


Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.ClientReplicableDataSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId) -> None\n", 
    "kind": "native_callable"
  }
}

### NetworkReplicationPointComponent.ClientReplicableDataSingleton.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.ClientReplicableDataSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### NetworkReplicationPointComponent.DynamicScriptComponent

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

### NetworkReplicationPointComponent.NetworkReplicationPointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_NetworkReplicationPointComponent__createAddState", 
    "_NetworkReplicationPointComponent__createRemoveState", 
    "_NetworkReplicationPointComponent__createUpdateState", 
    "_NetworkReplicationPointComponent__processCreation", 
    "_NetworkReplicationPointComponent__processRemoved", 
    "onDestroy", 
    "onLeaveWorld", 
    "setNested_status", 
    "setSlice_removed", 
    "setSlice_status"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__createAddState

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__createRemoveState

- Kind: method
- Signature: (self, nid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__createUpdateState

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__processCreation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__processRemoved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent.setNested_status

- Kind: method
- Signature: (self, changePath, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "changePath", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent.setSlice_removed

- Kind: method
- Signature: (self, changePath, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "changePath", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.NetworkReplicationPointComponent.setSlice_status

- Kind: method
- Signature: (self, changePath, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkReplicationPointComponent.NetworkReplicationPointComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "changePath", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkReplicationPointComponent.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkReplicationPointComponent.ObjectCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Remove

  Add

  Update

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Add", 
    "Remove", 
    "Update", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### NetworkReplicationPointComponent.ObjectCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkReplicationPointComponent.ObjectCommand"
}

### NetworkReplicationPointComponent.ReplicationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "active", 
    "commandType", 
    "networkID", 
    "parentID", 
    "prefabPath", 
    "recreateMethod"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### NetworkReplicationPointComponent.ReplicationState.active

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "NetworkReplicationPointComponent.ReplicationState"
}

### NetworkReplicationPointComponent.ReplicationState.commandType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "NetworkReplicationPointComponent.ReplicationState"
}

### NetworkReplicationPointComponent.ReplicationState.networkID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "NetworkReplicationPointComponent.ReplicationState"
}

### NetworkReplicationPointComponent.ReplicationState.parentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "NetworkReplicationPointComponent.ReplicationState"
}

### NetworkReplicationPointComponent.ReplicationState.prefabPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "NetworkReplicationPointComponent.ReplicationState"
}

### NetworkReplicationPointComponent.ReplicationState.recreateMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "NetworkReplicationPointComponent.ReplicationState"
}

### NetworkReplicationPointComponent._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- NetworkReplicationPointComponent.ClientReplicableDataSingleton — DECLARES_METHOD → NetworkReplicationPointComponent.ClientReplicableDataSingleton.add (Runtime class dictionary)
- NetworkReplicationPointComponent.ClientReplicableDataSingleton — DECLARES_METHOD → NetworkReplicationPointComponent.ClientReplicableDataSingleton.remove (Runtime class dictionary)
- NetworkReplicationPointComponent.ClientReplicableDataSingleton — DECLARES_METHOD → NetworkReplicationPointComponent.ClientReplicableDataSingleton.update (Runtime class dictionary)
- NetworkReplicationPointComponent.ClientReplicableDataSingleton — INHERITS → CGF.ISingleton (Runtime class __bases__)
- NetworkReplicationPointComponent.DynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__createAddState (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__createRemoveState (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__createUpdateState (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__processCreation (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent._NetworkReplicationPointComponent__processRemoved (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent.onDestroy (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent.onLeaveWorld (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent.setNested_status (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent.setSlice_removed (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — DECLARES_METHOD → NetworkReplicationPointComponent.NetworkReplicationPointComponent.setSlice_status (Runtime class dictionary)
- NetworkReplicationPointComponent.NetworkReplicationPointComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- NetworkReplicationPointComponent.ObjectCommand — DECLARES_PROPERTY → NetworkReplicationPointComponent.ObjectCommand.name (Runtime property descriptor)
- NetworkReplicationPointComponent.ObjectCommand — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- NetworkReplicationPointComponent.ReplicationState — DECLARES_PROPERTY → NetworkReplicationPointComponent.ReplicationState.active (Runtime property descriptor)
- NetworkReplicationPointComponent.ReplicationState — DECLARES_PROPERTY → NetworkReplicationPointComponent.ReplicationState.commandType (Runtime property descriptor)
- NetworkReplicationPointComponent.ReplicationState — DECLARES_PROPERTY → NetworkReplicationPointComponent.ReplicationState.networkID (Runtime property descriptor)
- NetworkReplicationPointComponent.ReplicationState — DECLARES_PROPERTY → NetworkReplicationPointComponent.ReplicationState.parentID (Runtime property descriptor)
- NetworkReplicationPointComponent.ReplicationState — DECLARES_PROPERTY → NetworkReplicationPointComponent.ReplicationState.prefabPath (Runtime property descriptor)
- NetworkReplicationPointComponent.ReplicationState — DECLARES_PROPERTY → NetworkReplicationPointComponent.ReplicationState.recreateMethod (Runtime property descriptor)
- NetworkReplicationPointComponent.ReplicationState — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- NetworkReplicationPointComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- NetworkReplicationPointComponent — IMPORTS → CGF (Runtime module namespace reference)
- NetworkReplicationPointComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:25Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
