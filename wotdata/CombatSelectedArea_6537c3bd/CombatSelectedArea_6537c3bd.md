# CombatSelectedArea runtime API

- Module: CombatSelectedArea
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:02Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### CombatSelectedArea

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "COLOR_WHITE", 
    "CombatSelectedArea", 
    "DEFAULT_RADIUS_MODEL", 
    "DEFAULT_ROTATE_MODEL", 
    "MARKER_HEIGHT", 
    "Math", 
    "OVER_TERRAIN_HEIGHT", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "division", 
    "math_utils"
  ]
}

### CombatSelectedArea.CombatSelectedArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "addLine", 
    "area", 
    "destroy", 
    "enableAccurateCollision", 
    "enableWaterCollision", 
    "pointInside", 
    "pointInsideCircle", 
    "position", 
    "relocate", 
    "setColor", 
    "setConstrainToArenaBounds", 
    "setGUIVisible", 
    "setMaxHeight", 
    "setNextPosition", 
    "setOverTerrainOffset", 
    "setSelectingDirection", 
    "setup", 
    "setupDefault", 
    "update", 
    "updateSize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CombatSelectedArea.CombatSelectedArea.addLine

- Kind: method
- Signature: (self, position, color, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "color", 
      "width", 
      "height"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

### CombatSelectedArea.CombatSelectedArea.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.enableAccurateCollision

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.enableWaterCollision

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.pointInside

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.pointInsideCircle

- Kind: method
- Signature: (self, point, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "radius"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CombatSelectedArea.CombatSelectedArea"
}

### CombatSelectedArea.CombatSelectedArea.relocate

- Kind: method
- Signature: (self, position, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "direction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setColor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setConstrainToArenaBounds

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setMaxHeight

- Kind: method
- Signature: (self, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "height"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setNextPosition

- Kind: method
- Signature: (self, nextPosition, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nextPosition", 
      "direction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setOverTerrainOffset

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offset"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setSelectingDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setup

- Kind: method
- Signature: (self, position, direction, size, visualPath, color, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "position", 
      "direction", 
      "size", 
      "visualPath", 
      "color", 
      "marker"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.setupDefault

- Kind: method
- Signature: (self, position, direction, size, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "direction", 
      "size", 
      "marker"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.CombatSelectedArea.updateSize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CombatSelectedArea.CombatSelectedArea", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/CombatSelectedArea.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CombatSelectedArea.DEFAULT_RADIUS_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### CombatSelectedArea.DEFAULT_ROTATE_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### CombatSelectedArea.MARKER_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### CombatSelectedArea.OVER_TERRAIN_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### CombatSelectedArea.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.addLine (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.destroy (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.enableAccurateCollision (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.enableWaterCollision (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.pointInside (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.pointInsideCircle (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.relocate (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setColor (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setConstrainToArenaBounds (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setGUIVisible (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setMaxHeight (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setNextPosition (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setOverTerrainOffset (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setSelectingDirection (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setup (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.setupDefault (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.update (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_METHOD → CombatSelectedArea.CombatSelectedArea.updateSize (Runtime class dictionary)
- CombatSelectedArea.CombatSelectedArea — DECLARES_PROPERTY → CombatSelectedArea.CombatSelectedArea.area (Runtime property descriptor)
- CombatSelectedArea.CombatSelectedArea — DECLARES_PROPERTY → CombatSelectedArea.CombatSelectedArea.position (Runtime property descriptor)
- CombatSelectedArea.CombatSelectedArea — INHERITS → __builtin__.object (Runtime class __bases__)
- CombatSelectedArea — IMPORTS → BigWorld (Runtime module namespace reference)
- CombatSelectedArea — IMPORTS → Math (Runtime module namespace reference)
- CombatSelectedArea — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:02Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 24 relationships.
