# hangar_selectable_objects.interfaces runtime API

- Module: hangar_selectable_objects.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:04Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### hangar_selectable_objects.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ISelectableLogic", 
    "ISelectableLogicCallback", 
    "ISelectableObject"
  ]
}

### hangar_selectable_objects.interfaces.ISelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hangar_selectable_objects.interfaces.ISelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCursorOver3dScene"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogicCallback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onFade3DEntity", 
    "onHighlight3DEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hangar_selectable_objects.interfaces.ISelectableLogicCallback.onFade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogicCallback", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableLogicCallback.onHighlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogicCallback", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "enabled", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hangar_selectable_objects.interfaces.ISelectableObject.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject"
}

### hangar_selectable_objects.interfaces.ISelectableObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableObject.onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableObject.onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableObject.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.interfaces.ISelectableObject.setHighlight

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 31, 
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

- hangar_selectable_objects.interfaces.ISelectableLogicCallback — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogicCallback.onFade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogicCallback — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogicCallback.onHighlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogicCallback — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.interfaces.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableObject.onMouseClick (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableObject.onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableObject.onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableObject.setEnable (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.interfaces.ISelectableObject.setHighlight (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject — DECLARES_PROPERTY → hangar_selectable_objects.interfaces.ISelectableObject.enabled (Runtime property descriptor)
- hangar_selectable_objects.interfaces.ISelectableObject — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:04Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
