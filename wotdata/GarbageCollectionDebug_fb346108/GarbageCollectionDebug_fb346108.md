# GarbageCollectionDebug runtime API

- Module: GarbageCollectionDebug
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:45Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### GarbageCollectionDebug

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "DEBUG_MSG", 
    "ERROR_MSG", 
    "GC_DEBUG_FLAGS", 
    "LIMIT_LEN", 
    "MAX_DEPTH", 
    "MAX_LEN", 
    "TEST_COMPLEX_LEAK", 
    "TEST_SIMPLE_LEAK", 
    "TestLeak", 
    "UnicodeFileAdapter", 
    "absolute_import", 
    "createBasicLeak", 
    "createComplexLeak", 
    "createTestLeaks", 
    "gc", 
    "gcDebugEnable", 
    "gcDisable", 
    "gcDump", 
    "gcEnable", 
    "gcIsLeakDetect", 
    "gcWriteLog", 
    "getContents", 
    "getGarbageGraph", 
    "getObjectData", 
    "getObjectReferrers", 
    "get_all_unique_loops", 
    "get_graph_text_repr", 
    "get_loops_graph", 
    "get_refs", 
    "itertools", 
    "objgraph", 
    "print_function", 
    "re", 
    "saveOptimizedGarbage", 
    "sys"
  ]
}

### GarbageCollectionDebug.DEBUG_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/bwdebug.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### GarbageCollectionDebug.ERROR_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/bwdebug.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### GarbageCollectionDebug.GC_DEBUG_FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### GarbageCollectionDebug.LIMIT_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### GarbageCollectionDebug.MAX_DEPTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### GarbageCollectionDebug.MAX_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### GarbageCollectionDebug.TEST_COMPLEX_LEAK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### GarbageCollectionDebug.TEST_SIMPLE_LEAK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### GarbageCollectionDebug.TestLeak

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### GarbageCollectionDebug.UnicodeFileAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "write", 
    "writelines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GarbageCollectionDebug.UnicodeFileAdapter.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GarbageCollectionDebug.UnicodeFileAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/compat/ioCompat.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.UnicodeFileAdapter.writelines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GarbageCollectionDebug.UnicodeFileAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/compat/ioCompat.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.createBasicLeak

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.createComplexLeak

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.createTestLeaks

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.gcDebugEnable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.gcDisable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.gcDump

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.gcEnable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.gcIsLeakDetect

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.gcWriteLog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "file", 
      "s", 
      "isError"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.getContents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "obj", 
      "indent"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.getGarbageGraph

- Kind: function
- Signature: (depth=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "depth"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.getObjectData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "obj", 
      "indent"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.getObjectReferrers

- Kind: function
- Signature: (obj, ignore)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "obj", 
      "ignore"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.get_all_unique_loops

- Kind: function
- Signature: (edges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "edges"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.get_graph_text_repr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "graph", 
      "garbage_ids", 
      "extra_info", 
      "refcounts", 
      "shortnames"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False", 
      "False", 
      "True"
    ], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.get_loops_graph

- Kind: function
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "content"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.get_refs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "obj", 
      "source_list", 
      "known_ids", 
      "get_unknown_referents"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GarbageCollectionDebug.saveOptimizedGarbage

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 515, 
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

- GarbageCollectionDebug.UnicodeFileAdapter — DECLARES_METHOD → GarbageCollectionDebug.UnicodeFileAdapter.write (Runtime class dictionary)
- GarbageCollectionDebug.UnicodeFileAdapter — DECLARES_METHOD → GarbageCollectionDebug.UnicodeFileAdapter.writelines (Runtime class dictionary)
- GarbageCollectionDebug.UnicodeFileAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- GarbageCollectionDebug — IMPORTS → gc (Runtime module namespace reference)
- GarbageCollectionDebug — IMPORTS → itertools (Runtime module namespace reference)
- GarbageCollectionDebug — IMPORTS → objgraph (Runtime module namespace reference)
- GarbageCollectionDebug — IMPORTS → re (Runtime module namespace reference)
- GarbageCollectionDebug — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:45Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 8 relationships.
