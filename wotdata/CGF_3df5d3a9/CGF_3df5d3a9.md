# CGF runtime API

- Module: CGF
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:23Z
- Symbols: 258
- Resources: 0

## Runtime symbols

### CGF

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 163, 
  "attribute_names": [
    "AccessReaction", 
    "AccessReactionData", 
    "ActivateReaction", 
    "ActiveOnly", 
    "All", 
    "BeingRemoved", 
    "Bool", 
    "CGF_COMPONENT_MARKER", 
    "CGF_REPLICABLE_COMPONENT_MARKER", 
    "C_ROOT_UUID", 
    "ChangeReaction", 
    "Client", 
    "ClientEditor", 
    "ClientServer", 
    "CommandQueue", 
    "ComponentAccessor", 
    "ComponentLink", 
    "CreateReaction", 
    "DEBUG_WORLD", 
    "DataLinks::PyDataLink<BW::uint64>", 
    "DataLinks::PyDataLink<Matrix>", 
    "DataLinks::PyDataLink<Quaternion>", 
    "DataLinks::PyDataLink<SuperModel>", 
    "DataLinks::PyDataLink<Vector2>", 
    "DataLinks::PyDataLink<Vector3>", 
    "DataLinks::PyDataLink<Vector4>", 
    "DataLinks::PyDataLink<bool>", 
    "DataLinks::PyDataLink<float>", 
    "DataLinks::PyDataLink<int>", 
    "DataLinks::PyDataLink<std::string>", 
    "DataLinks::PyDataLink<unsigned int>", 
    "DeactivateReaction", 
    "Domain", 
    "DynamicComponentAccess", 
    "DynamicSingletonAccess", 
    "Editor", 
    "EventsSingleton", 
    "Float", 
    "FloatList", 
    "GameObject", 
    "GameObjectManager", 
    "Has", 
    "HierarchyComponent", 
    "HierarchySingleton", 
    "IAccess", 
    "IClock", 
    "IComponent", 
    "IEvent", 
    "INVALID_UUID", 
    "IReaction", 
    "ISingleton", 
    "ISystem", 
    "IgnoreCentralizedCleaning", 
    "InactiveOnly", 
    "Int", 
    "IntList", 
    "IterateReaction", 
    "Link", 
    "LinkList", 
    "MarkedForRemoval", 
    "No", 
    "None", 
    "OptRo", 
    "OptRw", 
    "PendingGameObject", 
    "PeriodicIterateReaction", 
    "PropertyType", 
    "ReactHas", 
    "ReactOpt", 
    "ReactOptRo", 
    "ReactOptRw", 
    "ReactRo", 
    "ReactRw", 
    "Reactions", 
    "RegisterSystem", 
    "RemoveReaction", 
    "Ro", 
    "Root", 
    "Rw", 
    "SelfInactive", 
    "Server", 
    "ServerEditor", 
    "SingletonAccessReaction", 
    "SingletonAccessReactionData", 
    "SingletonAccessor", 
    "SingletonChangeReaction", 
    "SingletonChangeReactionData", 
    "StateFlags", 
    "Static", 
    "String", 
    "StringList", 
    "System", 
    "TransformComponent", 
    "TransformUpdateSystem", 
    "UUID", 
    "Vector2", 
    "Vector2List", 
    "Vector3", 
    "Vector3List", 
    "Vector4", 
    "Vector4List", 
    "World", 
    "WorldTime", 
    "addNetworkEntity", 
    "addWorldModule", 
    "cachePrefab", 
    "cachePrefabs", 
    "calcTotalComponents", 
    "calcTotalGameObjects", 
    "cancelCreateRequest", 
    "clearPrefabCache", 
    "createBoolLink", 
    "createFloatLink", 
    "createIntLink", 
    "createMatrixLink", 
    "createStringLink", 
    "createUInt64Link", 
    "createUIntLink", 
    "createVector2Link", 
    "createVector3Link", 
    "createVector4Link", 
    "disableCompletely", 
    "dumpCgfHierarchy", 
    "dumpCgfState", 
    "dumpCgfWorldHierarchy", 
    "dumpPostUpdateSystems", 
    "dumpUpdateSystems", 
    "enableCompletely", 
    "findClock", 
    "findHierarchySingleton", 
    "findInHierarchyWithComponent", 
    "findInHierarchyWithReaction", 
    "findParentWithComponent", 
    "findParentWithReaction", 
    "findSingleton", 
    "gameObject", 
    "getAllWorlds", 
    "getLinkObject", 
    "getSystem", 
    "isCgfEnabled", 
    "linkMatrixProvider", 
    "linkMatrixTranslation", 
    "listAllActiveGameObjects", 
    "listAllEmbeddedComponentTypes", 
    "listAllScriptTypes", 
    "loadAndCreatePrefab", 
    "loadAndCreatePrefabWithParent", 
    "loadAndCreatePrefabWithParentUUID", 
    "postEvent", 
    "query", 
    "registerComponent", 
    "registerEvent", 
    "registerModule", 
    "registerModulePath", 
    "removeGameObject", 
    "removeNetworkEntity", 
    "removePrefabsFromCache", 
    "removeWorldModule", 
    "resetLink", 
    "setLinkObject"
  ]
}

### CGF.AccessReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.AccessReactionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "contains", 
    "find", 
    "get"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.AccessReactionData.contains

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

contains(self: CGF.AccessReactionData, arg0: cgf::GameObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.AccessReactionData"
}

### CGF.AccessReactionData.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

find(*args, **kwargs)
Overloaded function.

1. find(self: CGF.AccessReactionData, arg0: cgf::GameObject) -> BW::ScriptObject

2. find(self: CGF.AccessReactionData, arg0: CGF.UUID) -> BW::ScriptObject

3. find(self: CGF.AccessReactionData, arg0: cgf::GameObject, *args) -> BW::ScriptObject

4. find(self: CGF.AccessReactionData, arg0: CGF.UUID, *args) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.AccessReactionData"
}

### CGF.AccessReactionData.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(*args, **kwargs)
Overloaded function.

1. get(self: CGF.AccessReactionData, arg0: cgf::GameObject) -> BW::ScriptObject

2. get(self: CGF.AccessReactionData, arg0: CGF.UUID) -> BW::ScriptObject

3. get(self: CGF.AccessReactionData, arg0: cgf::GameObject, *args) -> BW::ScriptObject

4. get(self: CGF.AccessReactionData, arg0: CGF.UUID, *args) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.AccessReactionData"
}

### CGF.ActivateReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.ActiveOnly

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.ChangeReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.CommandQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "activateGameObject", 
    "assignComponent", 
    "component", 
    "createComponent", 
    "createGameObject", 
    "createPendingGameObject", 
    "deactivateGameObject", 
    "empty", 
    "gameObject", 
    "gameObjectUuid", 
    "hasComponent", 
    "manager", 
    "pendingGameObject", 
    "removeComponent", 
    "removeGameObject", 
    "reserve", 
    "reserveExtra", 
    "setGameObjectName", 
    "setStateFlag", 
    "spaceID", 
    "submit"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.CommandQueue.activateGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activateGameObject(*args, **kwargs)
Overloaded function.

1. activateGameObject(self: CGF.CommandQueue, arg0: CGF.GameObject) -> None

2. activateGameObject(self: CGF.CommandQueue, arg0: CGF.PendingGameObject) -> None

3. activateGameObject(self: CGF.CommandQueue, arg0: CGF.UUID) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.assignComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

assignComponent(*args, **kwargs)
Overloaded function.

1. assignComponent(self: CGF.CommandQueue, pending: CGF.GameObject, component: BW::ScriptObject, disableDestroyCallback: bool = False) -> BW::ScriptObject

2. assignComponent(self: CGF.CommandQueue, pending: CGF.PendingGameObject, component: BW::ScriptObject, disableDestroyCallback: bool = False) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.component

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

component(*args, **kwargs)
Overloaded function.

1. component(self: CGF.CommandQueue, arg0: CGF.GameObject, arg1: BW::ScriptType) -> BW::ScriptObject

2. component(self: CGF.CommandQueue, arg0: CGF.PendingGameObject, arg1: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.createComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createComponent(*args, **kwargs)
Overloaded function.

1. createComponent(self: CGF.CommandQueue, arg0: CGF.GameObject, arg1: BW::ScriptType, *args, **kwargs) -> BW::ScriptObject

2. createComponent(self: CGF.CommandQueue, arg0: CGF.PendingGameObject, arg1: BW::ScriptType, *args, **kwargs) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.createGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createGameObject(*args, **kwargs)
Overloaded function.

1. createGameObject(self: CGF.CommandQueue, id: Optional[CGF.UUID] = None, name: Optional[unicode] = None) -> CGF.GameObject

2. createGameObject(self: CGF.CommandQueue, name: unicode) -> CGF.GameObject


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.createPendingGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createPendingGameObject(*args, **kwargs)
Overloaded function.

1. createPendingGameObject(self: CGF.CommandQueue, id: Optional[CGF.UUID] = None, name: Optional[unicode] = None) -> CGF.PendingGameObject

2. createPendingGameObject(self: CGF.CommandQueue, name: unicode) -> CGF.PendingGameObject


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.deactivateGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deactivateGameObject(*args, **kwargs)
Overloaded function.

1. deactivateGameObject(self: CGF.CommandQueue, arg0: CGF.GameObject) -> None

2. deactivateGameObject(self: CGF.CommandQueue, arg0: CGF.UUID) -> None

3. deactivateGameObject(self: CGF.CommandQueue, arg0: CGF.PendingGameObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.empty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

empty(self: CGF.CommandQueue) -> bool


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.gameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gameObject(*args, **kwargs)
Overloaded function.

1. gameObject(self: CGF.CommandQueue, arg0: CGF.PendingGameObject) -> CGF.GameObject

2. gameObject(self: CGF.CommandQueue, arg0: CGF.UUID) -> CGF.GameObject


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.gameObjectUuid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gameObjectUuid(self: CGF.CommandQueue, arg0: CGF.PendingGameObject) -> CGF.UUID


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.hasComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasComponent(*args, **kwargs)
Overloaded function.

1. hasComponent(self: CGF.CommandQueue, arg0: CGF.GameObject, arg1: BW::ScriptObject) -> bool

2. hasComponent(self: CGF.CommandQueue, arg0: CGF.PendingGameObject, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.manager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.pendingGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pendingGameObject(self: CGF.CommandQueue, arg0: CGF.UUID) -> CGF.PendingGameObject


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.removeComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeComponent(*args, **kwargs)
Overloaded function.

1. removeComponent(self: CGF.CommandQueue, arg0: CGF.GameObject, arg1: BW::ScriptObject) -> None

2. removeComponent(self: CGF.CommandQueue, arg0: CGF.PendingGameObject, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.removeGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeGameObject(*args, **kwargs)
Overloaded function.

1. removeGameObject(self: CGF.CommandQueue, arg0: CGF.GameObject) -> None

2. removeGameObject(self: CGF.CommandQueue, arg0: CGF.PendingGameObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.reserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reserve(self: CGF.CommandQueue, objects: int, components: int = 0, existingComponents: int = 0) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.reserveExtra

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reserveExtra(self: CGF.CommandQueue, objects: int, components: int = 0, existingComponents: int = 0) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.setGameObjectName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setGameObjectName(*args, **kwargs)
Overloaded function.

1. setGameObjectName(self: CGF.CommandQueue, arg0: CGF.GameObject, arg1: unicode) -> None

2. setGameObjectName(self: CGF.CommandQueue, arg0: CGF.PendingGameObject, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.setStateFlag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStateFlag(*args, **kwargs)
Overloaded function.

1. setStateFlag(self: CGF.CommandQueue, arg0: CGF.GameObject, arg1: CGF.StateFlags, arg2: bool) -> None

2. setStateFlag(self: CGF.CommandQueue, arg0: CGF.PendingGameObject, arg1: CGF.StateFlags, arg2: bool) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.CommandQueue"
}

### CGF.CommandQueue.submit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

submit(self: CGF.CommandQueue) -> None


Attributes JSON:
{
  "owner_class": "CGF.CommandQueue"
}

### CGF.ComponentAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "object"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.ComponentAccessor.object

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.ComponentAccessor"
}

### CGF.ComponentLink

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.CreateReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.DEBUG_WORLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### CGF.DataLinks::PyDataLink<BW::uint64>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<Matrix>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<Quaternion>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<SuperModel>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<Vector2>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<Vector3>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<Vector4>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<bool>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<float>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<int>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<std::string>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DataLinks::PyDataLink<unsigned int>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DeactivateReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.Domain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  ClientServer

  None

  Client

  Editor

  ServerEditor

  ClientEditor

  All

  Server

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "All", 
    "Client", 
    "ClientEditor", 
    "ClientServer", 
    "Editor", 
    "None", 
    "Server", 
    "ServerEditor", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.Domain.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.Domain"
}

### CGF.DynamicComponentAccess

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "findRead", 
    "findWrite", 
    "has"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DynamicComponentAccess.findRead

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findRead(*args, **kwargs)
Overloaded function.

1. findRead(self: CGF.DynamicComponentAccess, arg0: cgf::GameObject, arg1: BW::ScriptType) -> BW::ScriptObject

2. findRead(self: CGF.DynamicComponentAccess, arg0: CGF.UUID, arg1: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.DynamicComponentAccess"
}

### CGF.DynamicComponentAccess.findWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findWrite(*args, **kwargs)
Overloaded function.

1. findWrite(self: CGF.DynamicComponentAccess, arg0: cgf::GameObject, arg1: BW::ScriptType) -> BW::ScriptObject

2. findWrite(self: CGF.DynamicComponentAccess, arg0: CGF.UUID, arg1: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.DynamicComponentAccess"
}

### CGF.DynamicComponentAccess.has

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has(self: CGF.DynamicComponentAccess, go: cgf::GameObject, tp: BW::ScriptType) -> bool


Attributes JSON:
{
  "owner_class": "CGF.DynamicComponentAccess"
}

### CGF.DynamicSingletonAccess

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "findRead", 
    "findWrite", 
    "has"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.DynamicSingletonAccess.findRead

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findRead(self: CGF.DynamicSingletonAccess, arg0: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.DynamicSingletonAccess"
}

### CGF.DynamicSingletonAccess.findWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findWrite(self: CGF.DynamicSingletonAccess, arg0: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.DynamicSingletonAccess"
}

### CGF.DynamicSingletonAccess.has

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has(self: CGF.DynamicSingletonAccess, arg0: BW::ScriptType) -> bool


Attributes JSON:
{
  "owner_class": "CGF.DynamicSingletonAccess"
}

### CGF.EventsSingleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "postEvent"
  ], 
  "bases": [
    "CGF.ISingleton"
  ]
}

### CGF.EventsSingleton.postEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postEvent(self: CGF.EventsSingleton, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.EventsSingleton"
}

### CGF.GameObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "INVALID_GAME_OBJECT", 
    "activate", 
    "assignComponent", 
    "componentNames", 
    "deactivate", 
    "destroy", 
    "findRead", 
    "findWrite", 
    "hasComponent", 
    "id", 
    "index", 
    "isActive", 
    "isStatic", 
    "name", 
    "removeComponent", 
    "spaceID", 
    "uuid", 
    "valid", 
    "version"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.GameObject.INVALID_GAME_OBJECT

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activate(self: CGF.GameObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.assignComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

assignComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.componentNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

componentNames(self: CGF.GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deactivate(self: CGF.GameObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: CGF.GameObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.findRead

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findRead(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.findWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findWrite(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.hasComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.isStatic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.removeComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.uuid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.valid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObject.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObject"
}

### CGF.GameObjectManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "each", 
    "gamObjectName", 
    "gameObject", 
    "gameObjectUuid", 
    "getStateFlags", 
    "hasComponent", 
    "isActive", 
    "isFlagPresent", 
    "isGameObjectUUIDValid", 
    "isGameObjectValid", 
    "size", 
    "submitCommandQueue"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.GameObjectManager.each

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

each(self: CGF.GameObjectManager, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.gamObjectName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gamObjectName(self: CGF.GameObjectManager, arg0: cgf::GameObject) -> unicode


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.gameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gameObject(self: CGF.GameObjectManager, arg0: CGF.UUID) -> cgf::GameObject


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.gameObjectUuid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gameObjectUuid(self: CGF.GameObjectManager, arg0: cgf::GameObject) -> CGF.UUID


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.getStateFlags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStateFlags(self: CGF.GameObjectManager, arg0: cgf::GameObject) -> wg::Flags<cgf::StateFlags,void>


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.hasComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasComponent(self: CGF.GameObjectManager, arg0: cgf::GameObject, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.isActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isActive(self: CGF.GameObjectManager, arg0: cgf::GameObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.isFlagPresent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFlagPresent(self: CGF.GameObjectManager, arg0: cgf::GameObject, arg1: CGF.StateFlags) -> bool


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.isGameObjectUUIDValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isGameObjectUUIDValid(self: CGF.GameObjectManager, arg0: CGF.UUID) -> bool


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.isGameObjectValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isGameObjectValid(self: CGF.GameObjectManager, arg0: cgf::GameObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.GameObjectManager"
}

### CGF.GameObjectManager.submitCommandQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

submitCommandQueue(self: CGF.GameObjectManager, arg0: cgf::CommandQueue) -> None


Attributes JSON:
{
  "owner_class": "CGF.GameObjectManager"
}

### CGF.Has

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.HierarchyComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "parent", 
    "reset"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CGF.HierarchyComponent.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CGF.HierarchyComponent"
}

### CGF.HierarchyComponent.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: CGF.HierarchyComponent) -> None


Attributes JSON:
{
  "owner_class": "CGF.HierarchyComponent"
}

### CGF.HierarchySingleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "findFirstNodeByName", 
    "findNodesByName", 
    "getDirectChildren", 
    "getDirectChildrenIncludingInactive", 
    "getParent", 
    "getRecursiveChildren", 
    "getRecursiveChildrenIncludingInactive", 
    "getSelfAndRecursiveChildren", 
    "getSelfAndRecursiveChildrenIncludingInactive", 
    "getTopMostParent", 
    "hasChildren", 
    "hasParent", 
    "roots"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.HierarchySingleton.findFirstNodeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findFirstNodeByName(self: CGF.HierarchySingleton, arg0: cgf::GameObject, arg1: unicode) -> cgf::GameObject


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.findNodesByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findNodesByName(self: CGF.HierarchySingleton, arg0: cgf::GameObject, arg1: unicode) -> List[cgf::GameObject]


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getDirectChildren

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDirectChildren(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getDirectChildrenIncludingInactive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDirectChildrenIncludingInactive(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getParent(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> cgf::GameObject


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getRecursiveChildren

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRecursiveChildren(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getRecursiveChildrenIncludingInactive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRecursiveChildrenIncludingInactive(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getSelfAndRecursiveChildren

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSelfAndRecursiveChildren(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getSelfAndRecursiveChildrenIncludingInactive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSelfAndRecursiveChildrenIncludingInactive(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.getTopMostParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getTopMostParent(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> cgf::GameObject


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.hasChildren

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasChildren(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.hasParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasParent(self: CGF.HierarchySingleton, arg0: cgf::GameObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.HierarchySingleton.roots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.HierarchySingleton"
}

### CGF.IAccess

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.IClock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "frameIndex", 
    "gameTime", 
    "renderDelta", 
    "renderTime", 
    "serverDelta", 
    "serverTime", 
    "updateDelta"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.IClock.frameIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.IClock"
}

### CGF.IClock.gameTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.IClock"
}

### CGF.IClock.renderDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.IClock"
}

### CGF.IClock.renderTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.IClock"
}

### CGF.IClock.serverDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.IClock"
}

### CGF.IClock.serverTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.IClock"
}

### CGF.IClock.updateDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.IClock"
}

### CGF.IComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.IEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.IReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.ISingleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.ISystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.InactiveOnly

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.IterateReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.No

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.OptRo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.OptRw

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.PendingGameObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "valid"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.PendingGameObject.valid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

valid(self: CGF.PendingGameObject) -> bool


Attributes JSON:
{
  "owner_class": "CGF.PendingGameObject"
}

### CGF.PeriodicIterateReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.PropertyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Vector3

  String

  Int

  Vector2

  Float

  Vector4

  Link

  LinkList

  Bool

  IntList

  Vector4List

  FloatList

  StringList

  Vector2List

  Vector3List

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "Bool", 
    "Float", 
    "FloatList", 
    "Int", 
    "IntList", 
    "Link", 
    "LinkList", 
    "String", 
    "StringList", 
    "Vector2", 
    "Vector2List", 
    "Vector3", 
    "Vector3List", 
    "Vector4", 
    "Vector4List", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.PropertyType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.PropertyType"
}

### CGF.ReactHas

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.ReactOpt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.ReactOptRo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.ReactOptRw

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.ReactRo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.ReactRw

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.Reactions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.RegisterSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.RemoveReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.Ro

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.Rw

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IAccess"
  ]
}

### CGF.SingletonAccessReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.SingletonAccessReactionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "find", 
    "get", 
    "has"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.SingletonAccessReactionData.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

find(self: CGF.SingletonAccessReactionData) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.SingletonAccessReactionData"
}

### CGF.SingletonAccessReactionData.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: CGF.SingletonAccessReactionData) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.SingletonAccessReactionData"
}

### CGF.SingletonAccessReactionData.has

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has(self: CGF.SingletonAccessReactionData) -> bool


Attributes JSON:
{
  "owner_class": "CGF.SingletonAccessReactionData"
}

### CGF.SingletonAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.SingletonChangeReaction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IReaction"
  ]
}

### CGF.SingletonChangeReactionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.SingletonAccessReactionData"
  ]
}

### CGF.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  None

  BeingRemoved

  Static

  SelfInactive

  MarkedForRemoval

  Root

  IgnoreCentralizedCleaning

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BeingRemoved", 
    "IgnoreCentralizedCleaning", 
    "MarkedForRemoval", 
    "None", 
    "Root", 
    "SelfInactive", 
    "Static", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.StateFlags.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.StateFlags"
}

### CGF.System

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clock", 
    "gom", 
    "hierarchy", 
    "reaction", 
    "reactions", 
    "spaceID", 
    "world"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.System.clock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.System"
}

### CGF.System.gom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.System"
}

### CGF.System.hierarchy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.System"
}

### CGF.System.reaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reaction(self: CGF.System, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "CGF.System"
}

### CGF.System.reactions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.System"
}

### CGF.System.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.System"
}

### CGF.System.world

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.System"
}

### CGF.TransformComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "position", 
    "rotation", 
    "rotationPYR", 
    "rotationYPR", 
    "scale", 
    "transform", 
    "worldPosition", 
    "worldRotation", 
    "worldRotationPYR", 
    "worldRotationYPR", 
    "worldScale", 
    "worldTransform"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CGF.TransformComponent.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.rotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.rotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.worldPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.worldRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.worldRotationPYR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.worldRotationYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.worldScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformComponent.worldTransform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.TransformComponent"
}

### CGF.TransformUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### CGF.UUID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "generate", 
    "hash", 
    "higher", 
    "lower", 
    "valid"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.UUID.generate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

generate() -> CGF.UUID


Attributes JSON:
{
  "owner_class": "CGF.UUID"
}

### CGF.UUID.hash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.UUID"
}

### CGF.UUID.higher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.UUID"
}

### CGF.UUID.lower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.UUID"
}

### CGF.UUID.valid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.UUID"
}

### CGF.World

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clock", 
    "domain", 
    "id", 
    "name", 
    "objectManager", 
    "spaceID", 
    "updateCount"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.World.clock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.World"
}

### CGF.World.domain

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.World"
}

### CGF.World.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.World"
}

### CGF.World.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.World"
}

### CGF.World.objectManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.World"
}

### CGF.World.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.World"
}

### CGF.World.updateCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.World"
}

### CGF.WorldTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "frameIndex", 
    "gameTime", 
    "renderDelta", 
    "renderTime", 
    "serverDelta", 
    "serverTime", 
    "updateDelta"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CGF.WorldTime.frameIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.WorldTime"
}

### CGF.WorldTime.gameTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.WorldTime"
}

### CGF.WorldTime.renderDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.WorldTime"
}

### CGF.WorldTime.renderTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.WorldTime"
}

### CGF.WorldTime.serverDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.WorldTime"
}

### CGF.WorldTime.serverTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.WorldTime"
}

### CGF.WorldTime.updateDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CGF.WorldTime"
}

### CGF.addNetworkEntity

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

addNetworkEntity(arg0: BW::ScriptObject, arg1: unicode, arg2: unicode) -> bool


Attributes JSON:
{
  "callable": true
}

### CGF.addWorldModule

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

addWorldModule(arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.cachePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cachePrefab(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.cachePrefabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cachePrefabs(arg0: List[unicode]) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.calcTotalComponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

calcTotalComponents() -> int


Attributes JSON:
{
  "callable": true
}

### CGF.calcTotalGameObjects

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

calcTotalGameObjects() -> int


Attributes JSON:
{
  "callable": true
}

### CGF.cancelCreateRequest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cancelCreateRequest(space: int, uuid: BW::UUID) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.clearPrefabCache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clearPrefabCache() -> None


Attributes JSON:
{
  "callable": true
}

### CGF.createBoolLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createBoolLink(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createFloatLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createFloatLink(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createIntLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createIntLink(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createMatrixLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createMatrixLink(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createStringLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createStringLink(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createUInt64Link

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createUInt64Link(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createUIntLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createUIntLink(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createVector2Link

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createVector2Link(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createVector3Link

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createVector3Link(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.createVector4Link

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createVector4Link(arg0: BW::ScriptObject, arg1: unicode) -> object


Attributes JSON:
{
  "callable": true
}

### CGF.disableCompletely

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

disableCompletely() -> None


Attributes JSON:
{
  "callable": true
}

### CGF.dumpCgfHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumpCgfHierarchy(arg0: cgf::GameObject) -> unicode


Attributes JSON:
{
  "callable": true
}

### CGF.dumpCgfState

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumpCgfState() -> unicode


Attributes JSON:
{
  "callable": true
}

### CGF.dumpCgfWorldHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumpCgfWorldHierarchy(arg0: int) -> unicode


Attributes JSON:
{
  "callable": true
}

### CGF.dumpPostUpdateSystems

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumpPostUpdateSystems(arg0: int) -> unicode


Attributes JSON:
{
  "callable": true
}

### CGF.dumpUpdateSystems

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumpUpdateSystems(arg0: int) -> unicode


Attributes JSON:
{
  "callable": true
}

### CGF.enableCompletely

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

enableCompletely() -> None


Attributes JSON:
{
  "callable": true
}

### CGF.findClock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findClock() -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.findHierarchySingleton

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findHierarchySingleton(spaceID: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.findInHierarchyWithComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findInHierarchyWithComponent(gameObject: cgf::GameObject, reaction: BW::ScriptType, includingRoot: bool = False) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.findInHierarchyWithReaction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findInHierarchyWithReaction(gameObject: cgf::GameObject, reaction: CGF.AccessReactionData, includingRoot: bool = False) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.findParentWithComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findParentWithComponent(gameObject: cgf::GameObject, type: BW::ScriptType, includingSelf: bool = True) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.findParentWithReaction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findParentWithReaction(gameObject: cgf::GameObject, reaction: CGF.AccessReactionData) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.findSingleton

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findSingleton(spaceID: int, type: BW::ScriptType, readOnly: bool = False) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.gameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gameObject(*args, **kwargs)
Overloaded function.

1. gameObject(arg0: CGF.UUID) -> cgf::GameObject

2. gameObject(arg0: int, arg1: CGF.UUID) -> cgf::GameObject


Attributes JSON:
{
  "callable": true
}

### CGF.getAllWorlds

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getAllWorlds() -> List[int]


Attributes JSON:
{
  "callable": true
}

### CGF.getLinkObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getLinkObject(arg0: CGF.ComponentLink) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.getSystem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSystem(arg0: int, arg1: BW::ScriptType) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.isCgfEnabled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isCgfEnabled() -> bool


Attributes JSON:
{
  "callable": true
}

### CGF.linkMatrixProvider

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

linkMatrixProvider(arg0: Math.MatrixProvider) -> CGF.DataLinks::PyDataLink<Matrix>


Attributes JSON:
{
  "callable": true
}

### CGF.linkMatrixTranslation

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

linkMatrixTranslation(arg0: Math.MatrixProvider) -> CGF.DataLinks::PyDataLink<Vector3>


Attributes JSON:
{
  "callable": true
}

### CGF.listAllActiveGameObjects

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

listAllActiveGameObjects(arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true
}

### CGF.listAllEmbeddedComponentTypes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

listAllEmbeddedComponentTypes() -> BW::ScriptList


Attributes JSON:
{
  "callable": true
}

### CGF.listAllScriptTypes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

listAllScriptTypes() -> BW::ScriptList


Attributes JSON:
{
  "callable": true
}

### CGF.loadAndCreatePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreatePrefab(path: unicode, space: int, transform: BW::ScriptObject, callback: BW::ScriptObject = None, uuid: Optional[BW::UUID] = None) -> BW::UUID


Attributes JSON:
{
  "callable": true
}

### CGF.loadAndCreatePrefabWithParent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreatePrefabWithParent(path: unicode, parent: cgf::GameObject, transform: BW::ScriptObject, callback: BW::ScriptObject = None, uuid: Optional[BW::UUID] = None) -> BW::UUID


Attributes JSON:
{
  "callable": true
}

### CGF.loadAndCreatePrefabWithParentUUID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreatePrefabWithParentUUID(path: unicode, space: int, parent: BW::UUID, transform: BW::ScriptObject, callback: BW::ScriptObject = None, uuid: Optional[BW::UUID] = None) -> BW::UUID


Attributes JSON:
{
  "callable": true
}

### CGF.postEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

postEvent(arg0: int, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.query

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

query(arg0: int, *args) -> BW::ScriptList


Attributes JSON:
{
  "callable": true
}

### CGF.registerComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

registerComponent(arg0: BW::ScriptType, arg1: unicode, arg2: unicode, arg3: unicode, arg4: bool, arg5: bool, arg6: int, arg7: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.registerEvent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

registerEvent(arg0: BW::ScriptType) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.registerModule

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

registerModule(arg0: BW::ScriptType) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.registerModulePath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

registerModulePath(arg0: BW::ScriptType, arg1: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.removeGameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeGameObject(arg0: CGF.GameObject) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.removeNetworkEntity

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeNetworkEntity(arg0: BW::ScriptObject, arg1: unicode) -> bool


Attributes JSON:
{
  "callable": true
}

### CGF.removePrefabsFromCache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removePrefabsFromCache(arg0: List[unicode]) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.removeWorldModule

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeWorldModule(arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.resetLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

resetLink(arg0: CGF.ComponentLink) -> None


Attributes JSON:
{
  "callable": true
}

### CGF.setLinkObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setLinkObject(arg0: CGF.ComponentLink, arg1: cgf::GameObject) -> None


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CGF.AccessReactionData — DECLARES_METHOD → CGF.AccessReactionData.contains (Runtime class dictionary)
- CGF.AccessReactionData — DECLARES_METHOD → CGF.AccessReactionData.find (Runtime class dictionary)
- CGF.AccessReactionData — DECLARES_METHOD → CGF.AccessReactionData.get (Runtime class dictionary)
- CGF.AccessReactionData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.AccessReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.ActivateReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.ActiveOnly — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.ChangeReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.activateGameObject (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.assignComponent (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.component (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.createComponent (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.createGameObject (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.createPendingGameObject (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.deactivateGameObject (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.empty (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.gameObject (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.gameObjectUuid (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.hasComponent (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.pendingGameObject (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.removeComponent (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.removeGameObject (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.reserve (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.reserveExtra (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.setGameObjectName (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.setStateFlag (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_METHOD → CGF.CommandQueue.submit (Runtime class dictionary)
- CGF.CommandQueue — DECLARES_PROPERTY → CGF.CommandQueue.manager (Runtime property descriptor)
- CGF.CommandQueue — DECLARES_PROPERTY → CGF.CommandQueue.spaceID (Runtime property descriptor)
- CGF.CommandQueue — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.ComponentAccessor — DECLARES_PROPERTY → CGF.ComponentAccessor.object (Runtime property descriptor)
- CGF.ComponentAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.ComponentLink — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.CreateReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<BW::uint64> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<Matrix> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<Quaternion> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<SuperModel> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<Vector2> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<Vector3> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<Vector4> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<bool> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<float> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<int> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<std::string> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DataLinks::PyDataLink<unsigned int> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DeactivateReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.Domain — DECLARES_PROPERTY → CGF.Domain.name (Runtime property descriptor)
- CGF.Domain — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DynamicComponentAccess — DECLARES_METHOD → CGF.DynamicComponentAccess.findRead (Runtime class dictionary)
- CGF.DynamicComponentAccess — DECLARES_METHOD → CGF.DynamicComponentAccess.findWrite (Runtime class dictionary)
- CGF.DynamicComponentAccess — DECLARES_METHOD → CGF.DynamicComponentAccess.has (Runtime class dictionary)
- CGF.DynamicComponentAccess — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.DynamicSingletonAccess — DECLARES_METHOD → CGF.DynamicSingletonAccess.findRead (Runtime class dictionary)
- CGF.DynamicSingletonAccess — DECLARES_METHOD → CGF.DynamicSingletonAccess.findWrite (Runtime class dictionary)
- CGF.DynamicSingletonAccess — DECLARES_METHOD → CGF.DynamicSingletonAccess.has (Runtime class dictionary)
- CGF.DynamicSingletonAccess — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.EventsSingleton — DECLARES_METHOD → CGF.EventsSingleton.postEvent (Runtime class dictionary)
- CGF.EventsSingleton — INHERITS → CGF.ISingleton (Runtime class __bases__)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.each (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.gamObjectName (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.gameObject (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.gameObjectUuid (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.getStateFlags (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.hasComponent (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.isActive (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.isFlagPresent (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.isGameObjectUUIDValid (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.isGameObjectValid (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_METHOD → CGF.GameObjectManager.submitCommandQueue (Runtime class dictionary)
- CGF.GameObjectManager — DECLARES_PROPERTY → CGF.GameObjectManager.size (Runtime property descriptor)
- CGF.GameObjectManager — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.activate (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.assignComponent (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.componentNames (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.deactivate (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.destroy (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.findRead (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.findWrite (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.hasComponent (Runtime class dictionary)
- CGF.GameObject — DECLARES_METHOD → CGF.GameObject.removeComponent (Runtime class dictionary)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.INVALID_GAME_OBJECT (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.id (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.index (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.isActive (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.isStatic (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.name (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.spaceID (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.uuid (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.valid (Runtime property descriptor)
- CGF.GameObject — DECLARES_PROPERTY → CGF.GameObject.version (Runtime property descriptor)
- CGF.GameObject — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.Has — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.HierarchyComponent — DECLARES_METHOD → CGF.HierarchyComponent.reset (Runtime class dictionary)
- CGF.HierarchyComponent — DECLARES_PROPERTY → CGF.HierarchyComponent.parent (Runtime property descriptor)
- CGF.HierarchyComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.findFirstNodeByName (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.findNodesByName (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getDirectChildren (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getDirectChildrenIncludingInactive (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getParent (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getRecursiveChildren (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getRecursiveChildrenIncludingInactive (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getSelfAndRecursiveChildren (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getSelfAndRecursiveChildrenIncludingInactive (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.getTopMostParent (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.hasChildren (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_METHOD → CGF.HierarchySingleton.hasParent (Runtime class dictionary)
- CGF.HierarchySingleton — DECLARES_PROPERTY → CGF.HierarchySingleton.roots (Runtime property descriptor)
- CGF.HierarchySingleton — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.IAccess — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.IClock — DECLARES_PROPERTY → CGF.IClock.frameIndex (Runtime property descriptor)
- CGF.IClock — DECLARES_PROPERTY → CGF.IClock.gameTime (Runtime property descriptor)
- CGF.IClock — DECLARES_PROPERTY → CGF.IClock.renderDelta (Runtime property descriptor)
- CGF.IClock — DECLARES_PROPERTY → CGF.IClock.renderTime (Runtime property descriptor)
- CGF.IClock — DECLARES_PROPERTY → CGF.IClock.serverDelta (Runtime property descriptor)
- CGF.IClock — DECLARES_PROPERTY → CGF.IClock.serverTime (Runtime property descriptor)
- CGF.IClock — DECLARES_PROPERTY → CGF.IClock.updateDelta (Runtime property descriptor)
- CGF.IClock — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.IComponent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.IEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.IReaction — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.ISingleton — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.ISystem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.InactiveOnly — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.IterateReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.No — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.OptRo — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.OptRw — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.PendingGameObject — DECLARES_METHOD → CGF.PendingGameObject.valid (Runtime class dictionary)
- CGF.PendingGameObject — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.PeriodicIterateReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.PropertyType — DECLARES_PROPERTY → CGF.PropertyType.name (Runtime property descriptor)
- CGF.PropertyType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.ReactHas — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.ReactOptRo — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.ReactOptRw — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.ReactOpt — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.ReactRo — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.ReactRw — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.Reactions — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.RegisterSystem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.RemoveReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.Ro — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.Rw — INHERITS → CGF.IAccess (Runtime class __bases__)
- CGF.SingletonAccessReactionData — DECLARES_METHOD → CGF.SingletonAccessReactionData.find (Runtime class dictionary)
- CGF.SingletonAccessReactionData — DECLARES_METHOD → CGF.SingletonAccessReactionData.get (Runtime class dictionary)
- CGF.SingletonAccessReactionData — DECLARES_METHOD → CGF.SingletonAccessReactionData.has (Runtime class dictionary)
- CGF.SingletonAccessReactionData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.SingletonAccessReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.SingletonAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.SingletonChangeReactionData — INHERITS → CGF.SingletonAccessReactionData (Runtime class __bases__)
- CGF.SingletonChangeReaction — INHERITS → CGF.IReaction (Runtime class __bases__)
- CGF.StateFlags — DECLARES_PROPERTY → CGF.StateFlags.name (Runtime property descriptor)
- CGF.StateFlags — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.System — DECLARES_METHOD → CGF.System.reaction (Runtime class dictionary)
- CGF.System — DECLARES_PROPERTY → CGF.System.clock (Runtime property descriptor)
- CGF.System — DECLARES_PROPERTY → CGF.System.gom (Runtime property descriptor)
- CGF.System — DECLARES_PROPERTY → CGF.System.hierarchy (Runtime property descriptor)
- CGF.System — DECLARES_PROPERTY → CGF.System.reactions (Runtime property descriptor)
- CGF.System — DECLARES_PROPERTY → CGF.System.spaceID (Runtime property descriptor)
- CGF.System — DECLARES_PROPERTY → CGF.System.world (Runtime property descriptor)
- CGF.System — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.position (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.rotation (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.rotationPYR (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.rotationYPR (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.scale (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.transform (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.worldPosition (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.worldRotation (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.worldRotationPYR (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.worldRotationYPR (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.worldScale (Runtime property descriptor)
- CGF.TransformComponent — DECLARES_PROPERTY → CGF.TransformComponent.worldTransform (Runtime property descriptor)
- CGF.TransformComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CGF.TransformUpdateSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- CGF.UUID — DECLARES_METHOD → CGF.UUID.generate (Runtime class dictionary)
- CGF.UUID — DECLARES_PROPERTY → CGF.UUID.hash (Runtime property descriptor)
- CGF.UUID — DECLARES_PROPERTY → CGF.UUID.higher (Runtime property descriptor)
- CGF.UUID — DECLARES_PROPERTY → CGF.UUID.lower (Runtime property descriptor)
- CGF.UUID — DECLARES_PROPERTY → CGF.UUID.valid (Runtime property descriptor)
- CGF.UUID — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.WorldTime — DECLARES_PROPERTY → CGF.WorldTime.frameIndex (Runtime property descriptor)
- CGF.WorldTime — DECLARES_PROPERTY → CGF.WorldTime.gameTime (Runtime property descriptor)
- CGF.WorldTime — DECLARES_PROPERTY → CGF.WorldTime.renderDelta (Runtime property descriptor)
- CGF.WorldTime — DECLARES_PROPERTY → CGF.WorldTime.renderTime (Runtime property descriptor)
- CGF.WorldTime — DECLARES_PROPERTY → CGF.WorldTime.serverDelta (Runtime property descriptor)
- CGF.WorldTime — DECLARES_PROPERTY → CGF.WorldTime.serverTime (Runtime property descriptor)
- CGF.WorldTime — DECLARES_PROPERTY → CGF.WorldTime.updateDelta (Runtime property descriptor)
- CGF.WorldTime — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CGF.World — DECLARES_PROPERTY → CGF.World.clock (Runtime property descriptor)
- CGF.World — DECLARES_PROPERTY → CGF.World.domain (Runtime property descriptor)
- CGF.World — DECLARES_PROPERTY → CGF.World.id (Runtime property descriptor)
- CGF.World — DECLARES_PROPERTY → CGF.World.name (Runtime property descriptor)
- CGF.World — DECLARES_PROPERTY → CGF.World.objectManager (Runtime property descriptor)
- CGF.World — DECLARES_PROPERTY → CGF.World.spaceID (Runtime property descriptor)
- CGF.World — DECLARES_PROPERTY → CGF.World.updateCount (Runtime property descriptor)
- CGF.World — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:23Z | runtime_introspection | Read-only REPL inventory: 258 symbols and 199 relationships.
