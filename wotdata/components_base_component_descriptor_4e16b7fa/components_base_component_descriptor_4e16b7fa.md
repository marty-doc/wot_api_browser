# components_base.component_descriptor runtime API

- Module: components_base.component_descriptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:40Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### components_base.component_descriptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AutoProperty", 
    "ComponentController", 
    "ComponentDescriptor", 
    "ComponentDescriptorTyped", 
    "absolute_import"
  ]
}

### components_base.component_descriptor.AutoProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### components_base.component_descriptor.ComponentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### components_base.component_descriptor.ComponentController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentController.addComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentController.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentController.removeComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentController.touchDescriptor

- Kind: method
- Signature: (self, descriptorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ComponentDescriptor__isIterable", 
    "_ComponentDescriptor__setValue"
  ], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

### components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__isIterable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_descriptor.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__setValue

- Kind: method
- Signature: (self, instance, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "components_base.component_descriptor.ComponentDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instance", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_descriptor.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### components_base.component_descriptor.ComponentDescriptorTyped

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- components_base.component_descriptor.AutoProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.activate (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.addComponent (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.deactivate (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.destroy (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.registerComponent (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.removeComponent (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.reset (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — DECLARES_METHOD → components_base.component_descriptor.ComponentController.touchDescriptor (Runtime class dictionary)
- components_base.component_descriptor.ComponentController — INHERITS → __builtin__.object (Runtime class __bases__)
- components_base.component_descriptor.ComponentDescriptorTyped — INHERITS → components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- components_base.component_descriptor.ComponentDescriptor — DECLARES_METHOD → components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__isIterable (Runtime class dictionary)
- components_base.component_descriptor.ComponentDescriptor — DECLARES_METHOD → components_base.component_descriptor.ComponentDescriptor._ComponentDescriptor__setValue (Runtime class dictionary)
- components_base.component_descriptor.ComponentDescriptor — INHERITS → components_base.auto_properties.AutoProperty (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:40Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
