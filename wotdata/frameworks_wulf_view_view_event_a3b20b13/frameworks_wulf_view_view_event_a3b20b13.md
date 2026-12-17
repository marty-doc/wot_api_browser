# frameworks.wulf.view.view_event runtime API

- Module: frameworks.wulf.view.view_event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:54Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### frameworks.wulf.view.view_event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BoundingBox", 
    "Position2D", 
    "ViewEvent", 
    "absolute_import", 
    "typing"
  ]
}

### frameworks.wulf.view.view_event.BoundingBox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BoundingBox__height", 
    "_BoundingBox__width", 
    "height", 
    "width"
  ], 
  "bases": [
    "frameworks.wulf.view.view_event.Position2D"
  ]
}

### frameworks.wulf.view.view_event.BoundingBox.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.BoundingBox"
}

### frameworks.wulf.view.view_event.BoundingBox.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.BoundingBox"
}

### frameworks.wulf.view.view_event.Position2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Position2D__positionX", 
    "_Position2D__positionY", 
    "positionX", 
    "positionY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.view.view_event.Position2D.positionX

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.Position2D"
}

### frameworks.wulf.view.view_event.Position2D.positionY

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.Position2D"
}

### frameworks.wulf.view.view_event.ViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.view.view_event.ViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

### frameworks.wulf.view.view_event.ViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

### frameworks.wulf.view.view_event.ViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

### frameworks.wulf.view.view_event.ViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

### frameworks.wulf.view.view_event.ViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

### frameworks.wulf.view.view_event.ViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view_event.ViewEvent.hasArgument

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.view_event.ViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

### frameworks.wulf.view.view_event.ViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

### frameworks.wulf.view.view_event.ViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view_event.ViewEvent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks.wulf.view.view_event.BoundingBox — DECLARES_PROPERTY → frameworks.wulf.view.view_event.BoundingBox.height (Runtime property descriptor)
- frameworks.wulf.view.view_event.BoundingBox — DECLARES_PROPERTY → frameworks.wulf.view.view_event.BoundingBox.width (Runtime property descriptor)
- frameworks.wulf.view.view_event.BoundingBox — INHERITS → frameworks.wulf.view.view_event.Position2D (Runtime class __bases__)
- frameworks.wulf.view.view_event.Position2D — DECLARES_PROPERTY → frameworks.wulf.view.view_event.Position2D.positionX (Runtime property descriptor)
- frameworks.wulf.view.view_event.Position2D — DECLARES_PROPERTY → frameworks.wulf.view.view_event.Position2D.positionY (Runtime property descriptor)
- frameworks.wulf.view.view_event.Position2D — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_METHOD → frameworks.wulf.view.view_event.ViewEvent.getArgument (Runtime class dictionary)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_METHOD → frameworks.wulf.view.view_event.ViewEvent.hasArgument (Runtime class dictionary)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.bbox (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.contentID (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.decoratorID (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.direction (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.eventType (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.isOn (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.mouse (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — DECLARES_PROPERTY → frameworks.wulf.view.view_event.ViewEvent.targetViewID (Runtime property descriptor)
- frameworks.wulf.view.view_event.ViewEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view_event — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:54Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
