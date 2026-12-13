# battleground.component_loading runtime API

- Module: battleground.component_loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:15Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### battleground.component_loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "ComponentController", 
    "ComponentDescriptorTyped", 
    "CompositeLoaderMixin", 
    "ISelfAssembler", 
    "Loader", 
    "_processLoadedList", 
    "absolute_import", 
    "functools", 
    "loadComponentSystem", 
    "loadResourceMapping", 
    "stricted_loading", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### battleground.component_loading.ComponentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.component_loading.ComponentController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentController.addComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentController.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentController.removeComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentController.touchDescriptor

- Kind: method
- Signature: (self, descriptorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ComponentController"
}

### battleground.component_loading.ComponentDescriptorTyped

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

### battleground.component_loading.CompositeLoaderMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CompositeLoaderMixin__invoke", 
    "_piecesNum", 
    "appendPiece", 
    "prepareCompositeLoader"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.component_loading.CompositeLoaderMixin._CompositeLoaderMixin__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

### battleground.component_loading.CompositeLoaderMixin._piecesNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

### battleground.component_loading.CompositeLoaderMixin.appendPiece

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

### battleground.component_loading.CompositeLoaderMixin.prepareCompositeLoader

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.CompositeLoaderMixin"
}

### battleground.component_loading.ISelfAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.component_loading.ISelfAssembler.assembleOnLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.component_loading.ISelfAssembler"
}

### battleground.component_loading.Loader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.component_loading._processLoadedList

- Kind: function
- Signature: (componentSystemWeak, callback, resourceMapping, resourceList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.component_loading.loadComponentSystem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.component_loading.loadResourceMapping

- Kind: function
- Signature: (resourceMapping, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.component_loading.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.component_loading.viewvalues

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

- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.activate (Runtime class dictionary)
- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.addComponent (Runtime class dictionary)
- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.deactivate (Runtime class dictionary)
- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.destroy (Runtime class dictionary)
- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.registerComponent (Runtime class dictionary)
- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.removeComponent (Runtime class dictionary)
- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.reset (Runtime class dictionary)
- battleground.component_loading.ComponentController — DECLARES_METHOD → battleground.component_loading.ComponentController.touchDescriptor (Runtime class dictionary)
- battleground.component_loading.ComponentController — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.component_loading.ComponentDescriptorTyped — INHERITS → components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- battleground.component_loading.CompositeLoaderMixin — DECLARES_METHOD → battleground.component_loading.CompositeLoaderMixin._CompositeLoaderMixin__invoke (Runtime class dictionary)
- battleground.component_loading.CompositeLoaderMixin — DECLARES_METHOD → battleground.component_loading.CompositeLoaderMixin._piecesNum (Runtime class dictionary)
- battleground.component_loading.CompositeLoaderMixin — DECLARES_METHOD → battleground.component_loading.CompositeLoaderMixin.appendPiece (Runtime class dictionary)
- battleground.component_loading.CompositeLoaderMixin — DECLARES_METHOD → battleground.component_loading.CompositeLoaderMixin.prepareCompositeLoader (Runtime class dictionary)
- battleground.component_loading.CompositeLoaderMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.component_loading.ISelfAssembler — DECLARES_METHOD → battleground.component_loading.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.component_loading.ISelfAssembler — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.component_loading.Loader — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.component_loading — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.component_loading — IMPORTS → functools (Runtime module namespace reference)
- battleground.component_loading — IMPORTS → vehicle_systems.stricted_loading (Runtime module namespace reference)
- battleground.component_loading — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:15Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
