# Compound runtime API

- Module: Compound
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:40Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### Compound

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AppearanceDeactivatedEvent", 
    "AppearanceRefreshRequestedEvent", 
    "CompoundBasedComposerComponent", 
    "CompoundModel", 
    "DRIVE", 
    "FOLLOW", 
    "INVALID_NODE", 
    "LocalTransformNodeFollower", 
    "ModelNodeAdapter", 
    "NONE", 
    "NodeInteractType", 
    "NodeLeaderComponent", 
    "ROOT_NODE", 
    "dumpHierarchy", 
    "onClientCompositionAboutToBeRemoved"
  ]
}

### Compound.AppearanceDeactivatedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### Compound.AppearanceRefreshRequestedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### Compound.CompoundBasedComposerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "slots"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Compound.CompoundBasedComposerComponent.slots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.CompoundBasedComposerComponent"
}

### Compound.CompoundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "collide", 
    "containsAttachment", 
    "findPartHandleByNode", 
    "getBoundsForPart", 
    "getBoundsForRoot", 
    "getNodeNames", 
    "getNodes", 
    "getPartGeometryLink", 
    "getWorldMatrixCalculator", 
    "isInWorld", 
    "isValid", 
    "matrix", 
    "node", 
    "nodeByHandle", 
    "position", 
    "reset", 
    "root", 
    "setPartBoundingBoxAttachNode", 
    "setPartProperties", 
    "setPartVisible", 
    "setPartVisibleByName", 
    "setWorldTransform", 
    "setupFashions", 
    "setupPartFashion", 
    "skipColorPass", 
    "skipEdgeDrawerPass", 
    "skipShadowPass", 
    "visible"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Compound.CompoundModel.collide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

collide(self: Compound.CompoundModel, arg0: int, arg1: Vector3, arg2: Vector3) -> Tuple[float, Vector3]


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "collide(self: Compound.CompoundModel, arg0: int, arg1: Vector3, arg2: Vector3) -> Tuple[float, Vector3]\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.containsAttachment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

containsAttachment(self: Compound.CompoundModel, arg0: BigWorld.PyAttachment) -> bool


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "containsAttachment(self: Compound.CompoundModel, arg0: BigWorld.PyAttachment) -> bool\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.findPartHandleByNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findPartHandleByNode(self: Compound.CompoundModel, node: Compound.ModelNodeAdapter, seekOnlyRootNodes: bool = True) -> int


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "findPartHandleByNode(self: Compound.CompoundModel, node: Compound.ModelNodeAdapter, seekOnlyRootNodes: bool = True) -> int\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.getBoundsForPart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getBoundsForPart(self: Compound.CompoundModel, arg0: int) -> Math.MatrixProvider


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getBoundsForPart(self: Compound.CompoundModel, arg0: int) -> Math.MatrixProvider\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.getBoundsForRoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getBoundsForRoot(self: Compound.CompoundModel) -> Math.MatrixProvider


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getBoundsForRoot(self: Compound.CompoundModel) -> Math.MatrixProvider\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.getNodeNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNodeNames(self: Compound.CompoundModel) -> List[unicode]


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNodeNames(self: Compound.CompoundModel) -> List[unicode]\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.getNodes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNodes(self: Compound.CompoundModel, arg0: BW::ScriptObject, arg1: bool) -> Set[int]


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNodes(self: Compound.CompoundModel, arg0: BW::ScriptObject, arg1: bool) -> Set[int]\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.getPartGeometryLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPartGeometryLink(self: Compound.CompoundModel, arg0: int) -> 


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPartGeometryLink(self: Compound.CompoundModel, arg0: int) -> \n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.getWorldMatrixCalculator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWorldMatrixCalculator(self: Compound.CompoundModel, arg0: unicode) -> Math.MatrixProvider


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWorldMatrixCalculator(self: Compound.CompoundModel, arg0: unicode) -> Math.MatrixProvider\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.isInWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.CompoundModel.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: Compound.CompoundModel) -> bool


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isValid(self: Compound.CompoundModel) -> bool\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.matrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.CompoundModel.node

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

node(self: Compound.CompoundModel, nodeName: unicode, localMatrix: Math.MatrixProvider = None) -> Compound.ModelNodeAdapter


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "node(self: Compound.CompoundModel, nodeName: unicode, localMatrix: Math.MatrixProvider = None) -> Compound.ModelNodeAdapter\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.nodeByHandle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

nodeByHandle(self: Compound.CompoundModel, arg0: int) -> Compound.ModelNodeAdapter


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "nodeByHandle(self: Compound.CompoundModel, arg0: int) -> Compound.ModelNodeAdapter\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.CompoundModel.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Compound.CompoundModel) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Compound.CompoundModel) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.root

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.CompoundModel.setPartBoundingBoxAttachNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPartBoundingBoxAttachNode(self: Compound.CompoundModel, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPartBoundingBoxAttachNode(self: Compound.CompoundModel, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.setPartProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPartProperties(self: Compound.CompoundModel, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPartProperties(self: Compound.CompoundModel, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.setPartVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPartVisible(self: Compound.CompoundModel, arg0: int, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPartVisible(self: Compound.CompoundModel, arg0: int, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.setPartVisibleByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPartVisibleByName(self: Compound.CompoundModel, arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPartVisibleByName(self: Compound.CompoundModel, arg0: unicode, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.setWorldTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setWorldTransform(self: Compound.CompoundModel, arg0: Matrix) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setWorldTransform(self: Compound.CompoundModel, arg0: Matrix) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.setupFashions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupFashions(self: Compound.CompoundModel, arg0: List[BW::ICompoundFashion]) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupFashions(self: Compound.CompoundModel, arg0: List[BW::ICompoundFashion]) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.setupPartFashion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupPartFashion(self: Compound.CompoundModel, arg0: int, arg1: BW::ICompoundFashion) -> None


Attributes JSON:
{
  "owner_class": "Compound.CompoundModel", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupPartFashion(self: Compound.CompoundModel, arg0: int, arg1: BW::ICompoundFashion) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.CompoundModel.skipColorPass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.CompoundModel.skipEdgeDrawerPass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.CompoundModel.skipShadowPass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.CompoundModel.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.CompoundModel"
}

### Compound.LocalTransformNodeFollower

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "nodeHandle"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Compound.LocalTransformNodeFollower.nodeHandle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.LocalTransformNodeFollower"
}

### Compound.ModelNodeAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "attach", 
    "detach", 
    "isDangling", 
    "local", 
    "localMatrix", 
    "name", 
    "parent", 
    "position"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Compound.ModelNodeAdapter.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

attach(self: Compound.ModelNodeAdapter, pAttachment: BigWorld.PyAttachment, localOffset: Matrix = [     1.0000,     0.0000,     0.0000,     0.0000 ]
[     0.0000,     1.0000,     0.0000,     0.0000 ]
[     0.0000,     0.0000,     1.0000,     0.0000 ]
[     0.0000,     0.0000,     0.0000,     1.0000 ]
, castsShadow: bool = False) -> bool


Attributes JSON:
{
  "owner_class": "Compound.ModelNodeAdapter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "attach(self: Compound.ModelNodeAdapter, pAttachment: BigWorld.PyAttachment, localOffset: Matrix = [     1.0000,     0.0000,     0.0000,     0.0000 ]\n[     0.0000,     1.0000,     0.0000,     0.0000 ]\n[     0.0000,     0.0000,     1.0000,     0.0000 ]\n[     0.0000,     0.0000,     0.0000,     1.0000 ]\n, castsShadow: bool = False) -> bool\n", 
    "kind": "native_callable"
  }
}

### Compound.ModelNodeAdapter.detach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

detach(self: Compound.ModelNodeAdapter, arg0: BigWorld.PyAttachment) -> bool


Attributes JSON:
{
  "owner_class": "Compound.ModelNodeAdapter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "detach(self: Compound.ModelNodeAdapter, arg0: BigWorld.PyAttachment) -> bool\n", 
    "kind": "native_callable"
  }
}

### Compound.ModelNodeAdapter.isDangling

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.ModelNodeAdapter"
}

### Compound.ModelNodeAdapter.local

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.ModelNodeAdapter"
}

### Compound.ModelNodeAdapter.localMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Compound.ModelNodeAdapter"
}

### Compound.ModelNodeAdapter.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.ModelNodeAdapter"
}

### Compound.ModelNodeAdapter.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.ModelNodeAdapter"
}

### Compound.ModelNodeAdapter.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.ModelNodeAdapter"
}

### Compound.NodeInteractType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  FOLLOW

  NONE

  DRIVE

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DRIVE", 
    "FOLLOW", 
    "NONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Compound.NodeInteractType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Compound.NodeInteractType"
}

### Compound.NodeLeaderComponent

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

### Compound.ROOT_NODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Compound.dumpHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumpHierarchy(arg0: Compound.CompoundModel) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dumpHierarchy(arg0: Compound.CompoundModel) -> None\n", 
    "kind": "native_callable"
  }
}

### Compound.onClientCompositionAboutToBeRemoved

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

onClientCompositionAboutToBeRemoved(arg0: cgf::GameObject) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "onClientCompositionAboutToBeRemoved(arg0: cgf::GameObject) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Compound.AppearanceDeactivatedEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- Compound.AppearanceRefreshRequestedEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- Compound.CompoundBasedComposerComponent — DECLARES_PROPERTY → Compound.CompoundBasedComposerComponent.slots (Runtime property descriptor)
- Compound.CompoundBasedComposerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.collide (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.containsAttachment (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.findPartHandleByNode (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.getBoundsForPart (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.getBoundsForRoot (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.getNodeNames (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.getNodes (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.getPartGeometryLink (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.getWorldMatrixCalculator (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.isValid (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.node (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.nodeByHandle (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.reset (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.setPartBoundingBoxAttachNode (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.setPartProperties (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.setPartVisible (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.setPartVisibleByName (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.setWorldTransform (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.setupFashions (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_METHOD → Compound.CompoundModel.setupPartFashion (Runtime class dictionary)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.isInWorld (Runtime property descriptor)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.matrix (Runtime property descriptor)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.position (Runtime property descriptor)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.root (Runtime property descriptor)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.skipColorPass (Runtime property descriptor)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.skipEdgeDrawerPass (Runtime property descriptor)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.skipShadowPass (Runtime property descriptor)
- Compound.CompoundModel — DECLARES_PROPERTY → Compound.CompoundModel.visible (Runtime property descriptor)
- Compound.CompoundModel — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Compound.LocalTransformNodeFollower — DECLARES_PROPERTY → Compound.LocalTransformNodeFollower.nodeHandle (Runtime property descriptor)
- Compound.LocalTransformNodeFollower — INHERITS → CGF.IComponent (Runtime class __bases__)
- Compound.ModelNodeAdapter — DECLARES_METHOD → Compound.ModelNodeAdapter.attach (Runtime class dictionary)
- Compound.ModelNodeAdapter — DECLARES_METHOD → Compound.ModelNodeAdapter.detach (Runtime class dictionary)
- Compound.ModelNodeAdapter — DECLARES_PROPERTY → Compound.ModelNodeAdapter.isDangling (Runtime property descriptor)
- Compound.ModelNodeAdapter — DECLARES_PROPERTY → Compound.ModelNodeAdapter.local (Runtime property descriptor)
- Compound.ModelNodeAdapter — DECLARES_PROPERTY → Compound.ModelNodeAdapter.localMatrix (Runtime property descriptor)
- Compound.ModelNodeAdapter — DECLARES_PROPERTY → Compound.ModelNodeAdapter.name (Runtime property descriptor)
- Compound.ModelNodeAdapter — DECLARES_PROPERTY → Compound.ModelNodeAdapter.parent (Runtime property descriptor)
- Compound.ModelNodeAdapter — DECLARES_PROPERTY → Compound.ModelNodeAdapter.position (Runtime property descriptor)
- Compound.ModelNodeAdapter — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Compound.NodeInteractType — DECLARES_PROPERTY → Compound.NodeInteractType.name (Runtime property descriptor)
- Compound.NodeInteractType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Compound.NodeLeaderComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:40Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 47 relationships.
