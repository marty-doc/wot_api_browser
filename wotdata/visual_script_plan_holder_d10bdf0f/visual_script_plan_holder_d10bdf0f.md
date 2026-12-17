# visual_script.plan_holder runtime API

- Module: visual_script.plan_holder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:04Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### visual_script.plan_holder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LOG_ERROR", 
    "PlanHolder", 
    "absolute_import", 
    "viewitems"
  ]
}

### visual_script.plan_holder.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.plan_holder.PlanHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ERROR", 
    "INACTIVE", 
    "LOADED", 
    "LOADING", 
    "LOAD_CANCELED", 
    "_PlanHolder__inputParamCache", 
    "_PlanHolder__planName", 
    "_fetchInputParams", 
    "autoStart", 
    "isError", 
    "isLoadCanceled", 
    "isLoaded", 
    "key", 
    "load", 
    "loadOverTime", 
    "loadState", 
    "onLoad", 
    "params", 
    "plan", 
    "setOptionalInputParam", 
    "setOptionalInputParams", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.plan_holder.PlanHolder._fetchInputParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/plan_holder.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.plan_holder.PlanHolder.isError

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.isLoadCanceled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.load

- Kind: method
- Signature: (self, planName, aspect, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "planName", 
      "aspect", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/plan_holder.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.plan_holder.PlanHolder.loadOverTime

- Kind: method
- Signature: (self, planName, aspect, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "planName", 
      "aspect", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/plan_holder.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.plan_holder.PlanHolder.onLoad

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/plan_holder.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.plan_holder.PlanHolder.setOptionalInputParam

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/plan_holder.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.plan_holder.PlanHolder.setOptionalInputParams

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/plan_holder.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script.plan_holder.PlanHolder.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/plan_holder.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.plan_holder.viewitems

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

- visual_script.plan_holder.PlanHolder — DECLARES_METHOD → visual_script.plan_holder.PlanHolder._fetchInputParams (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder — DECLARES_METHOD → visual_script.plan_holder.PlanHolder.load (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder — DECLARES_METHOD → visual_script.plan_holder.PlanHolder.loadOverTime (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder — DECLARES_METHOD → visual_script.plan_holder.PlanHolder.onLoad (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder — DECLARES_METHOD → visual_script.plan_holder.PlanHolder.setOptionalInputParam (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder — DECLARES_METHOD → visual_script.plan_holder.PlanHolder.setOptionalInputParams (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder — DECLARES_METHOD → visual_script.plan_holder.PlanHolder.start (Runtime class dictionary)
- visual_script.plan_holder.PlanHolder — DECLARES_PROPERTY → visual_script.plan_holder.PlanHolder.isError (Runtime property descriptor)
- visual_script.plan_holder.PlanHolder — DECLARES_PROPERTY → visual_script.plan_holder.PlanHolder.isLoadCanceled (Runtime property descriptor)
- visual_script.plan_holder.PlanHolder — DECLARES_PROPERTY → visual_script.plan_holder.PlanHolder.isLoaded (Runtime property descriptor)
- visual_script.plan_holder.PlanHolder — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:04Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
