# items.readers.chassis_readers runtime API

- Module: items.readers.chassis_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:26Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### items.readers.chassis_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_UE_EDITOR", 
    "LOG_ERROR", 
    "ResMgr", 
    "SplineTrackPairDesc", 
    "Vehicular", 
    "_xml", 
    "absolute_import", 
    "chassis_components", 
    "component_constants", 
    "intern", 
    "lrange", 
    "math", 
    "readGroundNodesAndGroups", 
    "readLeveredSuspension", 
    "readSplineConfig", 
    "readSplineTrackPairDesc", 
    "readTraces", 
    "readTrackBasicParams", 
    "readTrackNodes", 
    "readTrackSplineParams", 
    "readWheelsAndGroups", 
    "shared_readers"
  ]
}

### items.readers.chassis_readers.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.chassis_readers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.chassis_readers.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.chassis_readers.LOG_ERROR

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

### items.readers.chassis_readers.SplineTrackPairDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getModelSet", 
    "atlasUTiles", 
    "atlasVTiles", 
    "leftDesc", 
    "prerequisites", 
    "rightDesc", 
    "segment2ModelLeft", 
    "segment2ModelRight", 
    "segment2Offset", 
    "segmentLength", 
    "segmentModelLeft", 
    "segmentModelRight", 
    "segmentModelSets", 
    "segmentOffset", 
    "trackPairIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.chassis_readers.SplineTrackPairDesc._getModelSet

- Kind: method
- Signature: (self, modelSetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.SplineTrackPairDesc.prerequisites

- Kind: method
- Signature: (self, modelSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelRight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.SplineTrackPairDesc.segmentModelLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.SplineTrackPairDesc.segmentModelRight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelSetName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/chassis_components.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### items.readers.chassis_readers.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### items.readers.chassis_readers.readGroundNodesAndGroups

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readLeveredSuspension

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readSplineConfig

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readSplineTrackPairDesc

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readTraces

- Kind: function
- Signature: (xmlCtx, section, centerOffset, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "centerOffset", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readTrackBasicParams

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readTrackNodes

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readTrackSplineParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.chassis_readers.readWheelsAndGroups

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/chassis_readers.py", 
    "first_line": 20, 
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

- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc._getModelSet (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.prerequisites (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelLeft (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelRight (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segmentModelLeft (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segmentModelRight (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.chassis_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → Vehicular (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items.components.chassis_components (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items.readers.shared_readers (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:26Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 14 relationships.
