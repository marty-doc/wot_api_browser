# cgf_components.highlight_component runtime API

- Module: cgf_components.highlight_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:34Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### cgf_components.highlight_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DynamicModelComponent", 
    "HighlightComponent", 
    "HighlightSystem", 
    "IsHighlighted", 
    "IsHoveredComponent", 
    "SelectionComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.highlight_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.highlight_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

### cgf_components.highlight_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

### cgf_components.highlight_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

### cgf_components.highlight_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.highlight_component.ComponentProperty"
}

### cgf_components.highlight_component.DynamicModelComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "attachToCompound", 
    "detachFromCompound", 
    "getModelName", 
    "getRootSuperModel", 
    "setMaterialDiffuseMap", 
    "setMaterialParameterFloat", 
    "setMaterialParameterVector2", 
    "setMaterialParameterVector3", 
    "setMaterialParameterVector4", 
    "setOverlayEnabled"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.highlight_component.DynamicModelComponent.attachToCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.detachFromCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.getModelName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getModelName(self: GenericComponents.DynamicModelComponent) -> unicode


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getModelName(self: GenericComponents.DynamicModelComponent) -> unicode\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.getRootSuperModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRootSuperModel(self: GenericComponents.DynamicModelComponent) -> 


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRootSuperModel(self: GenericComponents.DynamicModelComponent) -> \n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.setMaterialDiffuseMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.DynamicModelComponent.setOverlayEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.highlight_component.HighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.highlight_component.HighlightSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DynamicModelAccess", 
    "DynamicModelHighlightActivated", 
    "DynamicModelHighlightDeactivated", 
    "HighlightComponentDeactivated", 
    "HighlightModelIterate", 
    "HoverActivated", 
    "HoverDeactivated", 
    "Reactions", 
    "_HighlightSystem__edgeDetectDynamicModel", 
    "_HighlightSystem__enableGroupDraw", 
    "onDynamicModelHighlightAdded", 
    "onDynamicModelHighlightRemoved", 
    "onHighlightComponentRemoved", 
    "onHoverAdded", 
    "onHoverRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.highlight_component.HighlightSystem._HighlightSystem__edgeDetectDynamicModel

- Kind: method
- Signature: (self, enable, highlightComponent, dynamicModelComponent, dynamicModelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "enable", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.HighlightSystem._HighlightSystem__enableGroupDraw

- Kind: method
- Signature: (self, enable, groupName, highlightModelIterate, dynamicModelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "enable", 
      "groupName", 
      "highlightModelIterate", 
      "dynamicModelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightAdded

- Kind: method
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess, highlightModelIterate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess", 
      "highlightModelIterate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightRemoved

- Kind: method
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess, highlightModelIterate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess", 
      "highlightModelIterate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.HighlightSystem.onHighlightComponentRemoved

- Kind: method
- Signature: (self, highlightComponent, dynamicModelComponent, dynamicModelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "highlightComponent", 
      "dynamicModelComponent", 
      "dynamicModelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.HighlightSystem.onHoverAdded

- Kind: method
- Signature: (self, selection, gameObject, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "selection", 
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.HighlightSystem.onHoverRemoved

- Kind: method
- Signature: (self, selection, gameObject, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "selection", 
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.HighlightSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.highlight_component.HighlightSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/highlight_component.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.highlight_component.IsHighlighted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.highlight_component.IsHoveredComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.highlight_component.SelectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.highlight_component.registerComponent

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
    "first_line": 127, 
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

- cgf_components.highlight_component.ComponentProperty — DECLARES_METHOD → cgf_components.highlight_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.highlight_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.highlight_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.highlight_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.highlight_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.highlight_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.highlight_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.highlight_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.highlight_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.highlight_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.attachToCompound (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.detachFromCompound (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.getModelName (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.getRootSuperModel (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.setMaterialDiffuseMap (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterFloat (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector2 (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector3 (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.setMaterialParameterVector4 (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — DECLARES_METHOD → cgf_components.highlight_component.DynamicModelComponent.setOverlayEnabled (Runtime class dictionary)
- cgf_components.highlight_component.DynamicModelComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.highlight_component.HighlightComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem._HighlightSystem__edgeDetectDynamicModel (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem._HighlightSystem__enableGroupDraw (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightAdded (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem.onDynamicModelHighlightRemoved (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem.onHighlightComponentRemoved (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — DECLARES_METHOD → cgf_components.highlight_component.HighlightSystem.update (Runtime class dictionary)
- cgf_components.highlight_component.HighlightSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.highlight_component.IsHighlighted — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.IsHoveredComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component.SelectionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.highlight_component — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.highlight_component — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:34Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 32 relationships.
