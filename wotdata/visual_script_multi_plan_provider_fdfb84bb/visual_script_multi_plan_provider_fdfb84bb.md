# visual_script.multi_plan_provider runtime API

- Module: visual_script.multi_plan_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:04Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### visual_script.multi_plan_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 5, 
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

### visual_script.multi_plan_provider.MultiPlanCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "visual_script.multi_plan_provider.MultiPlanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanCache.getPlan

- Kind: method
- Signature: (self, componentName, planNamesAndParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentName", 
      "planNamesAndParams"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inputParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider._loadPlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "planName", 
      "params", 
      "autoStart", 
      "key", 
      "contextInstance", 
      "loadOverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.dict>", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "planName", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.getPlanNameWithKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "planName", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.isError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "planNames", 
      "autoStart"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.removePlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "planName", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.setContext

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParam

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.setOptionalInputParams

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.startPlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "planName", 
      "params", 
      "key", 
      "contextInstance", 
      "loadOverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.dict>", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.MultiPlanProvider.stopPlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.MultiPlanProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "planName", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.PlanHolder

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

### visual_script.multi_plan_provider.PlanHolder._fetchInputParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder", 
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
  "owner_class": "visual_script.multi_plan_provider.PlanHolder", 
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

### visual_script.multi_plan_provider.PlanHolder.loadOverTime

- Kind: method
- Signature: (self, planName, aspect, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder", 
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

### visual_script.multi_plan_provider.PlanHolder.onLoad

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder", 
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

### visual_script.multi_plan_provider.PlanHolder.setOptionalInputParam

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder", 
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

### visual_script.multi_plan_provider.PlanHolder.setOptionalInputParams

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder", 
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

### visual_script.multi_plan_provider.PlanHolder.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.PlanHolder", 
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

### visual_script.multi_plan_provider.PlanTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 0, 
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
  "attribute_count": 4, 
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
  "owner_class": "visual_script.multi_plan_provider.VScriptContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cls_name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "visual_script.multi_plan_provider.VScriptContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.VScriptContext.triggerEvent

- Kind: method
- Signature: (self, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.multi_plan_provider.VScriptContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### visual_script.multi_plan_provider.makeMultiPlanProvider

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "aspect", 
      "name", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/visual_script/multi_plan_provider.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.multi_plan_provider.viewvalues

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
    "first_line": 296, 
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

- 2026-12-17T13:15:04Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 45 relationships.
