# visual_script.plan_holder runtime API

- Module: visual_script.plan_holder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:57Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### visual_script.plan_holder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "callable": true
}

### visual_script.plan_holder.PlanHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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
  "owner_class": "visual_script.plan_holder.PlanHolder"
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
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.loadOverTime

- Kind: method
- Signature: (self, planName, aspect, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.onLoad

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.setOptionalInputParam

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.setOptionalInputParams

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.PlanHolder.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.plan_holder.PlanHolder"
}

### visual_script.plan_holder.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- 2026-12-13T12:37:57Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
