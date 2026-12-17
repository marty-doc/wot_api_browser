# cgf_network runtime API

- Module: cgf_network
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:16Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### cgf_network

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "C_INVALID_NETWORK_OBJECT_ID", 
    "ClientReplicableDataSingleton", 
    "NetworkComponent", 
    "NetworkEntity", 
    "NetworkKinematicTransformComponent", 
    "NetworkTransformComponent", 
    "ObjectCommand", 
    "PredefinedReplicablesRegistrySingleton", 
    "PredefinedReplicablesSystem", 
    "RecreateMethod", 
    "ReplicableComponent", 
    "ReplicableStateVector", 
    "ReplicationPointComponent", 
    "ReplicationState", 
    "SpaceReplicationPointTag", 
    "activateGameObject", 
    "createGameObject", 
    "createPrefabInstanceAuto", 
    "createReplicablePrefabInstance", 
    "deactivateGameObject", 
    "findGameObject", 
    "findReplicableComponentPropertiesByType", 
    "findReplicableComponentPropertiesByTypeInQueue", 
    "getGameObjectByNetworkID", 
    "getNetworkID", 
    "loadAndCreatePrefabAuto", 
    "loadAndCreatePrefabAutoWithParent", 
    "loadAndCreateReplicablePrefab", 
    "loadAndCreateReplicablePrefabWithParent", 
    "processCreateDynamicComponent", 
    "processDestroyDynamicComponent", 
    "removeGameObject"
  ]
}

### cgf_network.C_INVALID_NETWORK_OBJECT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cgf_network.ClientReplicableDataSingleton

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

### cgf_network.ClientReplicableDataSingleton.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf_network.ReplicationState) -> None


Attributes JSON:
{
  "owner_class": "cgf_network.ClientReplicableDataSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf_network.ReplicationState) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ClientReplicableDataSingleton.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId) -> None


Attributes JSON:
{
  "owner_class": "cgf_network.ClientReplicableDataSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ClientReplicableDataSingleton.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "cgf_network.ClientReplicableDataSingleton", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: cgf_network.ClientReplicableDataSingleton, arg0: cgf::network::ObjectNetworkId, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_network.NetworkComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "id"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_network.NetworkComponent.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.NetworkComponent"
}

### cgf_network.NetworkEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "entity", 
    "isConnected"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_network.NetworkEntity.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.NetworkEntity"
}

### cgf_network.NetworkEntity.isConnected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.NetworkEntity"
}

### cgf_network.NetworkKinematicTransformComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_network.NetworkTransformComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_network.ObjectCommand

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

### cgf_network.ObjectCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.ObjectCommand"
}

### cgf_network.PredefinedReplicablesRegistrySingleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "hash"
  ], 
  "bases": [
    "CGF.ISingleton"
  ]
}

### cgf_network.PredefinedReplicablesRegistrySingleton.hash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.PredefinedReplicablesRegistrySingleton"
}

### cgf_network.PredefinedReplicablesSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### cgf_network.RecreateMethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  PrefabRoot

  FromScratch

  PrefabChild

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FromScratch", 
    "PrefabChild", 
    "PrefabRoot", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### cgf_network.RecreateMethod.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.RecreateMethod"
}

### cgf_network.ReplicableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "networkID"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_network.ReplicableComponent.networkID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.ReplicableComponent"
}

### cgf_network.ReplicableStateVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "append", 
    "clear", 
    "extend", 
    "insert", 
    "pop"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### cgf_network.ReplicableStateVector.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: cgf_network.ReplicableStateVector, x: cgf_network.ReplicationState) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "cgf_network.ReplicableStateVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: cgf_network.ReplicableStateVector, x: cgf_network.ReplicationState) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ReplicableStateVector.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: cgf_network.ReplicableStateVector) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "cgf_network.ReplicableStateVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: cgf_network.ReplicableStateVector) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ReplicableStateVector.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: cgf_network.ReplicableStateVector, L: cgf_network.ReplicableStateVector) -> None

Extend the list by appending all the items in the given list

2. extend(self: cgf_network.ReplicableStateVector, L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "cgf_network.ReplicableStateVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: cgf_network.ReplicableStateVector, L: cgf_network.ReplicableStateVector) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: cgf_network.ReplicableStateVector, L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ReplicableStateVector.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: cgf_network.ReplicableStateVector, i: int, x: cgf_network.ReplicationState) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "cgf_network.ReplicableStateVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: cgf_network.ReplicableStateVector, i: int, x: cgf_network.ReplicationState) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ReplicableStateVector.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: cgf_network.ReplicableStateVector) -> cgf_network.ReplicationState

Remove and return the last item

2. pop(self: cgf_network.ReplicableStateVector, i: int) -> cgf_network.ReplicationState

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "cgf_network.ReplicableStateVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: cgf_network.ReplicableStateVector) -> cgf_network.ReplicationState\n\nRemove and return the last item\n\n2. pop(self: cgf_network.ReplicableStateVector, i: int) -> cgf_network.ReplicationState\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ReplicationPointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "updates"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_network.ReplicationPointComponent.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: cgf_network.ReplicationPointComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_network.ReplicationPointComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: cgf_network.ReplicationPointComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_network.ReplicationPointComponent.updates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_network.ReplicationPointComponent"
}

### cgf_network.ReplicationState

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

### cgf_network.ReplicationState.active

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_network.ReplicationState"
}

### cgf_network.ReplicationState.commandType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_network.ReplicationState"
}

### cgf_network.ReplicationState.networkID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_network.ReplicationState"
}

### cgf_network.ReplicationState.parentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_network.ReplicationState"
}

### cgf_network.ReplicationState.prefabPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_network.ReplicationState"
}

### cgf_network.ReplicationState.recreateMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_network.ReplicationState"
}

### cgf_network.SpaceReplicationPointTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_network.activateGameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

activateGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activateGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_network.createGameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_network.createPrefabInstanceAuto

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createPrefabInstanceAuto(spaceID: int, path: unicode, transform: BW::ScriptObject, parent: Optional[cgf::GameObject] = None) -> List[CGF.UUID]


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createPrefabInstanceAuto(spaceID: int, path: unicode, transform: BW::ScriptObject, parent: Optional[cgf::GameObject] = None) -> List[CGF.UUID]\n", 
    "kind": "native_callable"
  }
}

### cgf_network.createReplicablePrefabInstance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createReplicablePrefabInstance(spaceID: int, path: unicode, transform: BW::ScriptObject, parent: Optional[cgf::GameObject] = None) -> List[CGF.UUID]


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createReplicablePrefabInstance(spaceID: int, path: unicode, transform: BW::ScriptObject, parent: Optional[cgf::GameObject] = None) -> List[CGF.UUID]\n", 
    "kind": "native_callable"
  }
}

### cgf_network.deactivateGameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

deactivateGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "deactivateGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_network.findGameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> cgf::GameObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> cgf::GameObject\n", 
    "kind": "native_callable"
  }
}

### cgf_network.findReplicableComponentPropertiesByType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findReplicableComponentPropertiesByType(arg0: cgf::GameObject, arg1: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findReplicableComponentPropertiesByType(arg0: cgf::GameObject, arg1: BW::ScriptType) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### cgf_network.findReplicableComponentPropertiesByTypeInQueue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findReplicableComponentPropertiesByTypeInQueue(arg0: CGF.CommandQueue, arg1: CGF.PendingGameObject, arg2: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findReplicableComponentPropertiesByTypeInQueue(arg0: CGF.CommandQueue, arg1: CGF.PendingGameObject, arg2: BW::ScriptType) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### cgf_network.getGameObjectByNetworkID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getGameObjectByNetworkID(arg0: int, arg1: int) -> cgf::GameObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getGameObjectByNetworkID(arg0: int, arg1: int) -> cgf::GameObject\n", 
    "kind": "native_callable"
  }
}

### cgf_network.getNetworkID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getNetworkID(arg0: cgf::GameObject) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getNetworkID(arg0: cgf::GameObject) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_network.loadAndCreatePrefabAuto

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreatePrefabAuto(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None) -> CGF.UUID


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loadAndCreatePrefabAuto(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None) -> CGF.UUID\n", 
    "kind": "native_callable"
  }
}

### cgf_network.loadAndCreatePrefabAutoWithParent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreatePrefabAutoWithParent(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None, parent: Optional[cgf::GameObject] = None) -> CGF.UUID


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loadAndCreatePrefabAutoWithParent(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None, parent: Optional[cgf::GameObject] = None) -> CGF.UUID\n", 
    "kind": "native_callable"
  }
}

### cgf_network.loadAndCreateReplicablePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreateReplicablePrefab(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None) -> CGF.UUID


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loadAndCreateReplicablePrefab(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None) -> CGF.UUID\n", 
    "kind": "native_callable"
  }
}

### cgf_network.loadAndCreateReplicablePrefabWithParent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreateReplicablePrefabWithParent(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None, parent: Optional[cgf::GameObject] = None) -> CGF.UUID


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loadAndCreateReplicablePrefabWithParent(spaceID: int, path: unicode, transform: BW::ScriptObject, callback: BW::ScriptObject = None, parent: Optional[cgf::GameObject] = None) -> CGF.UUID\n", 
    "kind": "native_callable"
  }
}

### cgf_network.processCreateDynamicComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

processCreateDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "processCreateDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_network.processDestroyDynamicComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

processDestroyDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "processDestroyDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_network.removeGameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "removeGameObject(arg0: cgf::GameObject, arg1: CGF.UUID) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_network.ClientReplicableDataSingleton — DECLARES_METHOD → cgf_network.ClientReplicableDataSingleton.add (Runtime class dictionary)
- cgf_network.ClientReplicableDataSingleton — DECLARES_METHOD → cgf_network.ClientReplicableDataSingleton.remove (Runtime class dictionary)
- cgf_network.ClientReplicableDataSingleton — DECLARES_METHOD → cgf_network.ClientReplicableDataSingleton.update (Runtime class dictionary)
- cgf_network.ClientReplicableDataSingleton — INHERITS → CGF.ISingleton (Runtime class __bases__)
- cgf_network.NetworkComponent — DECLARES_PROPERTY → cgf_network.NetworkComponent.id (Runtime property descriptor)
- cgf_network.NetworkComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_network.NetworkEntity — DECLARES_PROPERTY → cgf_network.NetworkEntity.entity (Runtime property descriptor)
- cgf_network.NetworkEntity — DECLARES_PROPERTY → cgf_network.NetworkEntity.isConnected (Runtime property descriptor)
- cgf_network.NetworkEntity — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_network.NetworkKinematicTransformComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_network.NetworkTransformComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_network.ObjectCommand — DECLARES_PROPERTY → cgf_network.ObjectCommand.name (Runtime property descriptor)
- cgf_network.ObjectCommand — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_network.PredefinedReplicablesRegistrySingleton — DECLARES_PROPERTY → cgf_network.PredefinedReplicablesRegistrySingleton.hash (Runtime property descriptor)
- cgf_network.PredefinedReplicablesRegistrySingleton — INHERITS → CGF.ISingleton (Runtime class __bases__)
- cgf_network.PredefinedReplicablesSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- cgf_network.RecreateMethod — DECLARES_PROPERTY → cgf_network.RecreateMethod.name (Runtime property descriptor)
- cgf_network.RecreateMethod — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_network.ReplicableComponent — DECLARES_PROPERTY → cgf_network.ReplicableComponent.networkID (Runtime property descriptor)
- cgf_network.ReplicableComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_network.ReplicableStateVector — DECLARES_METHOD → cgf_network.ReplicableStateVector.append (Runtime class dictionary)
- cgf_network.ReplicableStateVector — DECLARES_METHOD → cgf_network.ReplicableStateVector.clear (Runtime class dictionary)
- cgf_network.ReplicableStateVector — DECLARES_METHOD → cgf_network.ReplicableStateVector.extend (Runtime class dictionary)
- cgf_network.ReplicableStateVector — DECLARES_METHOD → cgf_network.ReplicableStateVector.insert (Runtime class dictionary)
- cgf_network.ReplicableStateVector — DECLARES_METHOD → cgf_network.ReplicableStateVector.pop (Runtime class dictionary)
- cgf_network.ReplicableStateVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_network.ReplicationPointComponent — DECLARES_METHOD → cgf_network.ReplicationPointComponent.clear (Runtime class dictionary)
- cgf_network.ReplicationPointComponent — DECLARES_PROPERTY → cgf_network.ReplicationPointComponent.updates (Runtime property descriptor)
- cgf_network.ReplicationPointComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_network.ReplicationState — DECLARES_PROPERTY → cgf_network.ReplicationState.active (Runtime property descriptor)
- cgf_network.ReplicationState — DECLARES_PROPERTY → cgf_network.ReplicationState.commandType (Runtime property descriptor)
- cgf_network.ReplicationState — DECLARES_PROPERTY → cgf_network.ReplicationState.networkID (Runtime property descriptor)
- cgf_network.ReplicationState — DECLARES_PROPERTY → cgf_network.ReplicationState.parentID (Runtime property descriptor)
- cgf_network.ReplicationState — DECLARES_PROPERTY → cgf_network.ReplicationState.prefabPath (Runtime property descriptor)
- cgf_network.ReplicationState — DECLARES_PROPERTY → cgf_network.ReplicationState.recreateMethod (Runtime property descriptor)
- cgf_network.ReplicationState — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_network.SpaceReplicationPointTag — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:16Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 37 relationships.
