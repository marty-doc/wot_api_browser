# visual_script.multi_plan_provider runtime API

- Module: visual_script.multi_plan_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:57Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### visual_script.multi_plan_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Any", 
    "CallableProviderType", 
    "IS_DEVELOPMENT", 
    "Iterable", 
    "MultiPlanCache", 
    "MultiPlanProvider", 
    "PlanHolder", 
    "PlanTags", 
    "SoftException", 
    "VSE", 
    "VScriptContext", 
    "absolute_import", 
    "lmap", 
    "makeMultiPlanProvider", 
    "viewvalues"
  ]
}

### visual_script.multi_plan_provider.CallableProviderType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA", 
    "DEATH_ZONES", 
    "ENTITY", 
    "HANGAR", 
    "LOOT"
  ], 
  "bases": []
}

### visual_script.multi_plan_provider.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script.multi_plan_provider.Iterable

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

### visual_script.multi_plan_provider.MultiPlanCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "getPlan"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.MultiPlanCache.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanCache"
}

### visual_script.multi_plan_provider.MultiPlanCache.getPlan

- Kind: method
- Signature: (self, componentName, planNamesAndParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanCache"
}

### visual_script.multi_plan_provider.MultiPlanProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "LOAD_OVER_TIME", 
    "PLAN_KEY_SEPARATOR", 
    "_MultiPlanProvider__convertParams", 
    "_loadPlan", 
    "destroy", 
    "get", 
    "getPlanNameWithKey", 
    "isError", 
    "isLoaded", 
    "load", 
    "pause", 
    "removePlan", 
    "reset", 
    "restart", 
    "setContext", 
    "setOptionalInputParam", 
    "setOptionalInputParams", 
    "start", 
    "startPlan", 
    "stop", 
    "stopPlan"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.MultiPlanProvider._MultiPlanProvider__convertParams

- Kind: method
- Signature: (self, inputParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider._loadPlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.getPlanNameWithKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.isError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.removePlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.setContext

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParam

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParams

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.startPlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.MultiPlanProvider.stopPlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider"
}

### visual_script.multi_plan_provider.PlanHolder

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

### visual_script.multi_plan_provider.PlanHolder._fetchInputParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.isError

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.isLoadCanceled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.load

- Kind: method
- Signature: (self, planName, aspect, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.loadOverTime

- Kind: method
- Signature: (self, planName, aspect, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.onLoad

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.setOptionalInputParam

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.setOptionalInputParams

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanHolder.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder"
}

### visual_script.multi_plan_provider.PlanTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXTRA_TAGS", 
    "_tags", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.PlanTags.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.PlanTags"
}

### visual_script.multi_plan_provider.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### visual_script.multi_plan_provider.VScriptContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.multi_plan_provider.VScriptContext._is_sub_class_of

- Kind: method
- Signature: (cls, cls_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

### visual_script.multi_plan_provider.VScriptContext._vse_aspect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

### visual_script.multi_plan_provider.VScriptContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

### visual_script.multi_plan_provider.VScriptContext.triggerEvent

- Kind: method
- Signature: (self, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.VScriptContext"
}

### visual_script.multi_plan_provider.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

### visual_script.multi_plan_provider.makeMultiPlanProvider

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.multi_plan_provider.viewvalues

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

- visual_script.multi_plan_provider.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- visual_script.multi_plan_provider.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- visual_script.multi_plan_provider.MultiPlanCache — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanCache.destroy (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanCache — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanCache.getPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanCache — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider._MultiPlanProvider__convertParams (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider._loadPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.destroy (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.get (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.getPlanNameWithKey (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.isError (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.isLoaded (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.load (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.pause (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.removePlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.reset (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.restart (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.setContext (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParam (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParams (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.start (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.startPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.stop (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — DECLARES_METHOD → visual_script.multi_plan_provider.MultiPlanProvider.stopPlan (Runtime class dictionary)
- visual_script.multi_plan_provider.MultiPlanProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_METHOD → visual_script.multi_plan_provider.PlanHolder._fetchInputParams (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_METHOD → visual_script.multi_plan_provider.PlanHolder.load (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_METHOD → visual_script.multi_plan_provider.PlanHolder.loadOverTime (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_METHOD → visual_script.multi_plan_provider.PlanHolder.onLoad (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_METHOD → visual_script.multi_plan_provider.PlanHolder.setOptionalInputParam (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_METHOD → visual_script.multi_plan_provider.PlanHolder.setOptionalInputParams (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_METHOD → visual_script.multi_plan_provider.PlanHolder.start (Runtime class dictionary)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_PROPERTY → visual_script.multi_plan_provider.PlanHolder.isError (Runtime property descriptor)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_PROPERTY → visual_script.multi_plan_provider.PlanHolder.isLoadCanceled (Runtime property descriptor)
- visual_script.multi_plan_provider.PlanHolder — DECLARES_PROPERTY → visual_script.multi_plan_provider.PlanHolder.isLoaded (Runtime property descriptor)
- visual_script.multi_plan_provider.PlanHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.PlanTags — DECLARES_PROPERTY → visual_script.multi_plan_provider.PlanTags.tags (Runtime property descriptor)
- visual_script.multi_plan_provider.PlanTags — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- visual_script.multi_plan_provider.VScriptContext — DECLARES_METHOD → visual_script.multi_plan_provider.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.multi_plan_provider.VScriptContext — DECLARES_METHOD → visual_script.multi_plan_provider.VScriptContext.destroy (Runtime class dictionary)
- visual_script.multi_plan_provider.VScriptContext — DECLARES_METHOD → visual_script.multi_plan_provider.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.multi_plan_provider.VScriptContext — DECLARES_PROPERTY → visual_script.multi_plan_provider.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.multi_plan_provider.VScriptContext — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.multi_plan_provider — IMPORTS → VSE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:57Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 45 relationships.
