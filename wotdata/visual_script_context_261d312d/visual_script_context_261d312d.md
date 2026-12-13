# visual_script.context runtime API

- Module: visual_script.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:54Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### visual_script.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ASPECT", 
    "Callable", 
    "DispatchersHolder", 
    "FunctionType", 
    "IS_DEVELOPMENT", 
    "IS_PROCESS_REPLAY", 
    "MetaData", 
    "Sequence", 
    "SoftException", 
    "Tuple", 
    "UnsupportedMemberException", 
    "VScriptContext", 
    "absolute_import", 
    "getargspec", 
    "getmembers", 
    "getmro", 
    "ismethod", 
    "lzip", 
    "vse_context_effect_forward_event", 
    "vse_event_out", 
    "vse_forward_event", 
    "vse_func_call", 
    "vse_get_param_property", 
    "vse_get_property", 
    "vse_set_property", 
    "wraps"
  ]
}

### visual_script.context.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### visual_script.context.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### visual_script.context.DispatchersHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.context.FunctionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "func_closure", 
    "func_code", 
    "func_defaults", 
    "func_dict", 
    "func_doc", 
    "func_globals", 
    "func_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.context.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script.context.IS_PROCESS_REPLAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script.context.MetaData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT_OUT", 
    "FUNC_CALL", 
    "PROPERTY_GET", 
    "PROPERTY_PARAM_GET", 
    "PROPERTY_SET", 
    "UNDEFINED_SLOT_TYPE", 
    "make_res_record"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.context.MetaData.make_res_record

- Kind: method
- Signature: (res_type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.context.MetaData"
}

### visual_script.context.Sequence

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
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### visual_script.context.SoftException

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

### visual_script.context.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### visual_script.context.UnsupportedMemberException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### visual_script.context.VScriptContext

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

### visual_script.context.VScriptContext._is_sub_class_of

- Kind: method
- Signature: (cls, cls_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.context.VScriptContext"
}

### visual_script.context.VScriptContext._vse_aspect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.context.VScriptContext"
}

### visual_script.context.VScriptContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.context.VScriptContext"
}

### visual_script.context.VScriptContext.triggerEvent

- Kind: method
- Signature: (self, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.context.VScriptContext"
}

### visual_script.context.getargspec

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.getmembers

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.getmro

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.ismethod

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true
}

### visual_script.context.vse_context_effect_forward_event

- Kind: function
- Signature: (name, argsSpecs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.vse_event_out

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.vse_forward_event

- Kind: function
- Signature: (name, argsSpecs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.vse_func_call

- Kind: function
- Signature: (res, args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.vse_get_param_property

- Kind: function
- Signature: (res, args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.vse_get_property

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.vse_set_property

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.context.wraps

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

- visual_script.context.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.context.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.context.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- visual_script.context.DispatchersHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.context.FunctionType — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.context.MetaData — DECLARES_METHOD → visual_script.context.MetaData.make_res_record (Runtime class dictionary)
- visual_script.context.MetaData — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.context.Sequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- visual_script.context.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- visual_script.context.Sequence — INHERITS → typing.Container (Runtime class __bases__)
- visual_script.context.Sequence — INHERITS → typing.Iterable (Runtime class __bases__)
- visual_script.context.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- visual_script.context.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.context.UnsupportedMemberException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- visual_script.context.VScriptContext — DECLARES_METHOD → visual_script.context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.context.VScriptContext — DECLARES_METHOD → visual_script.context.VScriptContext.destroy (Runtime class dictionary)
- visual_script.context.VScriptContext — DECLARES_METHOD → visual_script.context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.context.VScriptContext — DECLARES_PROPERTY → visual_script.context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.context.VScriptContext — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:54Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 19 relationships.
