# components_base.component_controller runtime API

- Module: components_base.component_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:54Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### components_base.component_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AutoPropertyInitMetaclass", 
    "ComponentController", 
    "absolute_import", 
    "typing", 
    "with_metaclass"
  ]
}

### components_base.component_controller.AutoPropertyInitMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### components_base.component_controller.ComponentController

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

### components_base.component_controller.ComponentController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.ComponentController.addComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.ComponentController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.ComponentController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.ComponentController.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.ComponentController.removeComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.ComponentController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.ComponentController.touchDescriptor

- Kind: method
- Signature: (self, descriptorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_controller.ComponentController"
}

### components_base.component_controller.with_metaclass

- Kind: function
- Signature: (meta, *bases)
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

- components_base.component_controller.AutoPropertyInitMetaclass — INHERITS → __builtin__.type (Runtime class __bases__)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.activate (Runtime class dictionary)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.addComponent (Runtime class dictionary)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.deactivate (Runtime class dictionary)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.destroy (Runtime class dictionary)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.registerComponent (Runtime class dictionary)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.removeComponent (Runtime class dictionary)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.reset (Runtime class dictionary)
- components_base.component_controller.ComponentController — DECLARES_METHOD → components_base.component_controller.ComponentController.touchDescriptor (Runtime class dictionary)
- components_base.component_controller.ComponentController — INHERITS → __builtin__.object (Runtime class __bases__)
- components_base.component_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:54Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
