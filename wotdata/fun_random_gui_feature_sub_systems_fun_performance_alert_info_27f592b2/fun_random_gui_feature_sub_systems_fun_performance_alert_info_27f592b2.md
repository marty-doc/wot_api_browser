# fun_random.gui.feature.sub_systems.fun_performance_alert_info runtime API

- Module: fun_random.gui.feature.sub_systems.fun_performance_alert_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:26Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_performance_alert_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FunPerformanceParameter", 
    "GraphicsPresetAnalyzerHandler", 
    "HighPerformanceGroupHandler", 
    "MediumPerformanceGroupHandler", 
    "PerformanceAlertInfo", 
    "PerformanceGroup", 
    "RenderPipelineAnalyzerHandler", 
    "_ALERT_HANDLERS", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.FunPerformanceParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "HIGH_RISK", 
    "MEDIUM_RISK", 
    "RECOMMENDED_GRAPHICS_PRESET", 
    "RENDER_PIPELINE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler", 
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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler", 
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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler", 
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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_DEFAULT_ALERT_GROUP", 
    "_analyzeClientSystem", 
    "performanceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo._analyzeClientSystem

- Kind: method
- Signature: (self, alertType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alertType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_alert_info.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo.performanceGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo"
}

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceGroup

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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler.analyze

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler", 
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

### fun_random.gui.feature.sub_systems.fun_performance_alert_info._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.sub_systems.fun_performance_alert_info.FunPerformanceParameter — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo._analyzeClientSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo.performanceGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler — INHERITS → fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:26Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
