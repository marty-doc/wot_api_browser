# DebugManager runtime API

- Module: DebugManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:56Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### DebugManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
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
  "attribute_count": 12, 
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
  "attribute_count": 20, 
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
  "attribute_count": 15, 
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
  "callable": true
}

### DebugManager.clearObject

- Kind: function
- Signature: (groupID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.isGroupEnabled

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.registerObject

- Kind: function
- Signature: (groupID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.removeGroup

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.removeObject

- Kind: function
- Signature: (groupID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.setGroupEnabled

- Kind: function
- Signature: (groupID, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showBox3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showCircle2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showCircle3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showCylinder

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showLine2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showLine3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showMessage

- Kind: function
- Signature: (groupID, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showPoint2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showPoint3D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showRectangle2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showSphere

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showText2D

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugManager.showText3D

- Kind: function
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

- DebugManager.COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- DebugManager.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- DebugManager.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- DebugManager.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- DebugManager.Iterable — INHERITS → typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:09Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 5 relationships.
