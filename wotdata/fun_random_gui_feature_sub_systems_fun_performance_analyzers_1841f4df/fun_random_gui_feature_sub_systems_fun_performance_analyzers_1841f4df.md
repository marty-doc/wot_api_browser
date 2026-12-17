# fun_random.gui.feature.sub_systems.fun_performance_analyzers runtime API

- Module: fun_random.gui.feature.sub_systems.fun_performance_analyzers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:26Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_performance_analyzers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "GraphicsPresetAnalyzerHandler", 
    "HighPerformanceGroupHandler", 
    "IPerformanceAlertHandler", 
    "MediumPerformanceGroupHandler", 
    "PerformanceGroup", 
    "RenderPipelineAnalyzerHandler", 
    "absolute_import", 
    "isLowPreset"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GraphicsPresetAnalyzerHandler__ALERT_LEVELS_KEYS", 
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_analyzers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_analyzers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_analyzers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_analyzers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_analyzers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.isLowPreset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 285, 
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

- fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:26Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
