# gui.graphics_optimization_controller.utils runtime API

- Module: gui.graphics_optimization_controller.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:36Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.graphics_optimization_controller.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Math", 
    "OptimizationSetting", 
    "PERMANENT_SETTING_ID", 
    "getRectBounds", 
    "getSettingsNames", 
    "rescaleRectBounds", 
    "typing"
  ]
}

### gui.graphics_optimization_controller.utils.OptimizationSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OptimizationSetting__id", 
    "_OptimizationSetting__isInvert", 
    "id", 
    "isInvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.graphics_optimization_controller.utils.OptimizationSetting.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.utils.OptimizationSetting"
}

### gui.graphics_optimization_controller.utils.OptimizationSetting.isInvert

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.utils.OptimizationSetting"
}

### gui.graphics_optimization_controller.utils.PERMANENT_SETTING_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.graphics_optimization_controller.utils.getRectBounds

- Kind: function
- Signature: (x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/utils.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.utils.getSettingsNames

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/utils.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.utils.rescaleRectBounds

- Kind: function
- Signature: (scale, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "scale", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/utils.py", 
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

- gui.graphics_optimization_controller.utils.OptimizationSetting — DECLARES_PROPERTY → gui.graphics_optimization_controller.utils.OptimizationSetting.id (Runtime property descriptor)
- gui.graphics_optimization_controller.utils.OptimizationSetting — DECLARES_PROPERTY → gui.graphics_optimization_controller.utils.OptimizationSetting.isInvert (Runtime property descriptor)
- gui.graphics_optimization_controller.utils.OptimizationSetting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.utils — IMPORTS → Math (Runtime module namespace reference)
- gui.graphics_optimization_controller.utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:36Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.
