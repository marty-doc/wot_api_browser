# future.builtins.newsuper runtime API

- Module: future.builtins.newsuper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:30Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### future.builtins.newsuper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FunctionType", 
    "PY26", 
    "PY3", 
    "_SENTINEL", 
    "_builtin_super", 
    "absolute_import", 
    "find_owner", 
    "newsuper", 
    "superm", 
    "sys"
  ]
}

### future.builtins.newsuper.FunctionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

Attributes JSON:
{
  "attribute_count": 7, 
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

### future.builtins.newsuper.PY26

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.builtins.newsuper.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.builtins.newsuper._builtin_super

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

super(type, obj) -> bound super object; requires isinstance(obj, type)
super(type) -> unbound super object
super(type, type2) -> bound super object; requires issubclass(type2, type)
Typical use to call a cooperative superclass method:
class C(B):
    def meth(self, arg):
        super(C, self).meth(arg)

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.builtins.newsuper.find_owner

- Kind: function
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newsuper.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newsuper.newsuper

- Kind: function
- Signature: (typ=<object object at 0x0000000043C98BB0>, type_or_obj=<object object at 0x0000000043C98BB0>, framedepth=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "typ", 
      "type_or_obj", 
      "framedepth"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.object>", 
      "<default:__builtin__.object>", 
      "1"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newsuper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.newsuper.superm

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newsuper.py", 
    "first_line": 107, 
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

- future.builtins.newsuper.FunctionType — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.newsuper._builtin_super — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.newsuper — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:30Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 3 relationships.
