# last_stand.gui.shared.utils.performance_analyzer runtime API

- Module: last_stand.gui.shared.utils.performance_analyzer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:53Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### last_stand.gui.shared.utils.performance_analyzer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_PERFORMANCE_GROUP_LIMITS", 
    "HARDWARE_SCORE_PARAMS", 
    "IntEnum", 
    "LimitType", 
    "PerformanceAnalyzerMixin", 
    "PerformanceGroup", 
    "_logger", 
    "absolute_import", 
    "getGraphicsEngineValue", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

### last_stand.gui.shared.utils.performance_analyzer.HARDWARE_SCORE_PARAMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.shared.utils.performance_analyzer.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### last_stand.gui.shared.utils.performance_analyzer.LimitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PerformanceAnalyzerMixin__analyzeClientSystem", 
    "_PerformanceAnalyzerMixin__performanceGroup", 
    "getPerformanceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin._PerformanceAnalyzerMixin__analyzeClientSystem

- Kind: method
- Signature: (self, groupLimitMap, defaultGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/utils/performance_analyzer.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/utils/performance_analyzer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.utils.performance_analyzer.PerformanceGroup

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

### last_stand.gui.shared.utils.performance_analyzer._logger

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

### last_stand.gui.shared.utils.performance_analyzer.getGraphicsEngineValue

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
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.utils.performance_analyzer.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.shared.utils.performance_analyzer.HARDWARE_SCORE_PARAMS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.LimitType — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin — DECLARES_METHOD → last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin._PerformanceAnalyzerMixin__analyzeClientSystem (Runtime class dictionary)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin — DECLARES_METHOD → last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin.getPerformanceGroup (Runtime class dictionary)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.shared.utils.performance_analyzer — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.shared.utils.performance_analyzer — IMPORTS → logging (Runtime module namespace reference)
- last_stand.gui.shared.utils.performance_analyzer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:53Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
