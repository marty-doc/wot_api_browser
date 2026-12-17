# cgf_components.hover_group_components runtime API

- Module: cgf_components.hover_group_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:35Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### cgf_components.hover_group_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "HoverGroupSystem", 
    "HoverGroupTrackerComponent", 
    "HoverSoundComponent", 
    "HoverableComponent", 
    "IsHoveredComponent", 
    "SoundGroups", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.hover_group_components.ComponentProperty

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

### cgf_components.hover_group_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.ComponentProperty", 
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

### cgf_components.hover_group_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

### cgf_components.hover_group_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

### cgf_components.hover_group_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

### cgf_components.hover_group_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hover_group_components.ComponentProperty"
}

### cgf_components.hover_group_components.HoverGroupSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HoverGroupTrackerAccess", 
    "HoverSoundActivated", 
    "HoverSoundDeactivated", 
    "HoverableActivated", 
    "HoverableDeactivated", 
    "Reactions", 
    "onHoverAdded", 
    "onHoverRemoved", 
    "onHoverSoundAdded", 
    "onHoverSoundRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.hover_group_components.HoverGroupSystem.onHoverAdded

- Kind: method
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hoverableComponent", 
      "gameObject", 
      "hoverGroupTrackerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_group_components.HoverGroupSystem.onHoverRemoved

- Kind: method
- Signature: (self, hoverableComponent, gameObject, hoverGroupTrackerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hoverableComponent", 
      "gameObject", 
      "hoverGroupTrackerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundAdded

- Kind: method
- Signature: (self, hoverSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoverSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundRemoved

- Kind: method
- Signature: (self, hoverSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoverSound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_group_components.HoverGroupSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.HoverGroupSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_group_components.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_group_components.HoverGroupTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addHoveredGO", 
    "domain", 
    "editorTitle", 
    "group", 
    "removeHoveredGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_group_components.HoverGroupTrackerComponent.addHoveredGO

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.HoverGroupTrackerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_group_components.HoverGroupTrackerComponent.removeHoveredGO

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_group_components.HoverGroupTrackerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_group_components.HoverSoundComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "hoverAddingSound", 
    "hoverRemovingSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_group_components.HoverableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "groupTracker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_group_components.IsHoveredComponent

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

### cgf_components.hover_group_components.registerComponent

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

- cgf_components.hover_group_components.ComponentProperty — DECLARES_METHOD → cgf_components.hover_group_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.hover_group_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_group_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.hover_group_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_group_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.hover_group_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_group_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.hover_group_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_group_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.hover_group_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.HoverGroupSystem — DECLARES_METHOD → cgf_components.hover_group_components.HoverGroupSystem.onHoverAdded (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem — DECLARES_METHOD → cgf_components.hover_group_components.HoverGroupSystem.onHoverRemoved (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem — DECLARES_METHOD → cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundAdded (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem — DECLARES_METHOD → cgf_components.hover_group_components.HoverGroupSystem.onHoverSoundRemoved (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem — DECLARES_METHOD → cgf_components.hover_group_components.HoverGroupSystem.update (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.hover_group_components.HoverGroupTrackerComponent — DECLARES_METHOD → cgf_components.hover_group_components.HoverGroupTrackerComponent.addHoveredGO (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupTrackerComponent — DECLARES_METHOD → cgf_components.hover_group_components.HoverGroupTrackerComponent.removeHoveredGO (Runtime class dictionary)
- cgf_components.hover_group_components.HoverGroupTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.HoverSoundComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.HoverableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components.IsHoveredComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_group_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.hover_group_components — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:35Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
