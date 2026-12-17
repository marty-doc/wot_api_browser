# grinch.cgf.presents runtime API

- Module: grinch.cgf.presents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:59Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### grinch.cgf.presents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "EntityGOSync", 
    "Math", 
    "PresentCarrySystem", 
    "PresentComponent", 
    "PresentStackComponent", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "getScoreComponent", 
    "isPlayerAvatar", 
    "math_utils", 
    "presentAngleVector", 
    "registerComponent", 
    "weakref"
  ]
}

### grinch.cgf.presents.ComponentProperty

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

### grinch.cgf.presents.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.presents.ComponentProperty", 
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

### grinch.cgf.presents.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

### grinch.cgf.presents.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

### grinch.cgf.presents.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

### grinch.cgf.presents.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

### grinch.cgf.presents.EntityGOSync

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### grinch.cgf.presents.EntityGOSync.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.presents.EntityGOSync"
}

### grinch.cgf.presents.PresentCarrySystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EntitySyncAccess", 
    "PresentActivated", 
    "PresentIterate", 
    "Reactions", 
    "StackActivated", 
    "TransformAccess", 
    "_PresentCarrySystem__getVehicle", 
    "_PresentCarrySystem__setPresentType", 
    "setCounter", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__getVehicle

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__setPresentType

- Kind: method
- Signature: (self, present, isBig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "present", 
      "isBig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.PresentCarrySystem.setCounter

- Kind: method
- Signature: (self, go, presents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "presents"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.PresentCarrySystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.PresentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "bigPresent", 
    "category", 
    "editorTitle", 
    "getVehicle", 
    "present", 
    "rotationTarget", 
    "setVehicle", 
    "top", 
    "topY", 
    "topYBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.presents.PresentComponent.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.presents.PresentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.PresentComponent.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.presents.PresentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.PresentStackComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "appearance", 
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.presents.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.presents.getScoreComponent

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.presents.registerComponent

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

- grinch.cgf.presents.ComponentProperty — DECLARES_METHOD → grinch.cgf.presents.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.presents.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.presents.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.presents.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.presents.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.presents.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.presents.EntityGOSync — DECLARES_PROPERTY → grinch.cgf.presents.EntityGOSync.entity (Runtime property descriptor)
- grinch.cgf.presents.EntityGOSync — INHERITS → CGF.IComponent (Runtime class __bases__)
- grinch.cgf.presents.PresentCarrySystem — DECLARES_METHOD → grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__getVehicle (Runtime class dictionary)
- grinch.cgf.presents.PresentCarrySystem — DECLARES_METHOD → grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__setPresentType (Runtime class dictionary)
- grinch.cgf.presents.PresentCarrySystem — DECLARES_METHOD → grinch.cgf.presents.PresentCarrySystem.setCounter (Runtime class dictionary)
- grinch.cgf.presents.PresentCarrySystem — DECLARES_METHOD → grinch.cgf.presents.PresentCarrySystem.update (Runtime class dictionary)
- grinch.cgf.presents.PresentCarrySystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.presents.PresentComponent — DECLARES_METHOD → grinch.cgf.presents.PresentComponent.getVehicle (Runtime class dictionary)
- grinch.cgf.presents.PresentComponent — DECLARES_METHOD → grinch.cgf.presents.PresentComponent.setVehicle (Runtime class dictionary)
- grinch.cgf.presents.PresentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.presents.PresentStackComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.presents — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.presents — IMPORTS → Math (Runtime module namespace reference)
- grinch.cgf.presents — IMPORTS → math_utils (Runtime module namespace reference)
- grinch.cgf.presents — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:59Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
