# visual_script.contexts.cgf_context runtime API

- Module: visual_script.contexts.cgf_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:01Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### visual_script.contexts.cgf_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "CGFGameObjectContext", 
    "GameObjectWrapper", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "SLOT_TYPE", 
    "VScriptContext", 
    "absolute_import", 
    "createContext", 
    "dependencyImporter", 
    "getCurrentAspect", 
    "getPlanTags", 
    "vse_event_out", 
    "vse_get_property", 
    "weakref"
  ]
}

### visual_script.contexts.cgf_context.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.contexts.cgf_context.CGFGameObjectContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getArena", 
    "getSelf", 
    "onGameObjectClick", 
    "onGameObjectHoverIn", 
    "onGameObjectHoverOut", 
    "onTriggerEvent"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script.contexts.cgf_context.CGFGameObjectContext.getArena

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.cgf_context.CGFGameObjectContext.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectClick

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverIn

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverOut

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.cgf_context.CGFGameObjectContext.onTriggerEvent

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.cgf_context.GameObjectWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.contexts.cgf_context.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script.contexts.cgf_context.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script.contexts.cgf_context.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.contexts.cgf_context.VScriptContext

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

### visual_script.contexts.cgf_context.VScriptContext._is_sub_class_of

- Kind: method
- Signature: (cls, cls_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext", 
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

### visual_script.contexts.cgf_context.VScriptContext._vse_aspect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext"
}

### visual_script.contexts.cgf_context.VScriptContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext", 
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

### visual_script.contexts.cgf_context.VScriptContext.triggerEvent

- Kind: method
- Signature: (self, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext", 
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

### visual_script.contexts.cgf_context.createContext

- Kind: function
- Signature: (go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/cgf_context.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.cgf_context.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dependency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.cgf_context.getCurrentAspect

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/cgf_context.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.cgf_context.getPlanTags

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/cgf_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.cgf_context.vse_event_out

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.cgf_context.vse_get_property

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.contexts.cgf_context.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context.CGFGameObjectContext — DECLARES_METHOD → visual_script.contexts.cgf_context.CGFGameObjectContext.getArena (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext — DECLARES_METHOD → visual_script.contexts.cgf_context.CGFGameObjectContext.getSelf (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext — DECLARES_METHOD → visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectClick (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext — DECLARES_METHOD → visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverIn (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext — DECLARES_METHOD → visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverOut (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext — DECLARES_METHOD → visual_script.contexts.cgf_context.CGFGameObjectContext.onTriggerEvent (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.contexts.cgf_context.GameObjectWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context.VScriptContext — DECLARES_METHOD → visual_script.contexts.cgf_context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.contexts.cgf_context.VScriptContext — DECLARES_METHOD → visual_script.contexts.cgf_context.VScriptContext.destroy (Runtime class dictionary)
- visual_script.contexts.cgf_context.VScriptContext — DECLARES_METHOD → visual_script.contexts.cgf_context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.contexts.cgf_context.VScriptContext — DECLARES_PROPERTY → visual_script.contexts.cgf_context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.contexts.cgf_context.VScriptContext — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script.contexts.cgf_context — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:01Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 17 relationships.
