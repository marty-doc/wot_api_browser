# DebugManager runtime API

- Module: DebugManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:59Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### DebugManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "COLORS", 
    "DebugManagerImpl", 
    "Dict", 
    "Iterable", 
    "TYPE_CHECKING", 
    "_impl", 
    "absolute_import", 
    "clearObject", 
    "isGroupEnabled", 
    "registerObject", 
    "removeGroup", 
    "removeObject", 
    "setGroupEnabled", 
    "showBox3D", 
    "showCircle2D", 
    "showCircle3D", 
    "showCylinder", 
    "showLine2D", 
    "showLine3D", 
    "showMessage", 
    "showPoint2D", 
    "showPoint3D", 
    "showRectangle2D", 
    "showSphere", 
    "showText2D", 
    "showText3D"
  ]
}

### DebugManager.COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BLUE", 
    "DARK_BLUE", 
    "DARK_GREEN", 
    "DEFAULT", 
    "GREEN", 
    "RED", 
    "WHITE", 
    "ZERO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DebugManager.DebugManagerImpl

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### DebugManager.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### DebugManager.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### DebugManager.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### DebugManager._impl

- Kind: function
- Signature: (f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "f"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.clearObject

- Kind: function
- Signature: (groupID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.isGroupEnabled

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.registerObject

- Kind: function
- Signature: (groupID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.removeGroup

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.removeObject

- Kind: function
- Signature: (groupID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.setGroupEnabled

- Kind: function
- Signature: (groupID, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupID", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showBox3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "groupID", 
      "name", 
      "center", 
      "direction", 
      "size", 
      "entityID", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>", 
      "", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showCircle2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "groupID", 
      "name", 
      "center", 
      "radius", 
      "isPixels", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showCircle3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "groupID", 
      "name", 
      "center", 
      "radius", 
      "entityID", 
      "normal", 
      "color", 
      "segments"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.long>", 
      "36"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showCylinder

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "groupID", 
      "name", 
      "start", 
      "end", 
      "radius", 
      "entityID", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showLine2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "groupID", 
      "name", 
      "positions", 
      "isLabel", 
      "isPixels", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showLine3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "groupID", 
      "name", 
      "positions", 
      "entityID", 
      "isArrow", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showMessage

- Kind: function
- Signature: (groupID, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "groupID", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showPoint2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "groupID", 
      "name", 
      "positions", 
      "isPixels", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showPoint3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "groupID", 
      "name", 
      "positions", 
      "entityID", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showRectangle2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "groupID", 
      "name", 
      "start", 
      "end", 
      "isPixels", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showSphere

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "groupID", 
      "name", 
      "center", 
      "radius", 
      "entityID", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showText2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "groupID", 
      "name", 
      "text", 
      "position", 
      "isPixels", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugManager.showText3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "groupID", 
      "name", 
      "info", 
      "position", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      ""
    ], 
    "filename": "scripts/common/DebugManager.py", 
    "first_line": 119, 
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

- DebugManager.COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- DebugManager.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- DebugManager.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- DebugManager.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- DebugManager.Iterable — INHERITS → typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:59Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 5 relationships.
