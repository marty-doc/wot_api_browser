# GarbageCollectionDebug runtime API

- Module: GarbageCollectionDebug
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:49Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### GarbageCollectionDebug

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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
  "callable": true
}

### GarbageCollectionDebug.ERROR_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": []
}

### GarbageCollectionDebug.UnicodeFileAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "GarbageCollectionDebug.UnicodeFileAdapter"
}

### GarbageCollectionDebug.UnicodeFileAdapter.writelines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GarbageCollectionDebug.UnicodeFileAdapter"
}

### GarbageCollectionDebug.createBasicLeak

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.createComplexLeak

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.createTestLeaks

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.gcDebugEnable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.gcDisable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.gcDump

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.gcEnable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.gcIsLeakDetect

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.gcWriteLog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.getContents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.getGarbageGraph

- Kind: function
- Signature: (depth=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.getObjectData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.getObjectReferrers

- Kind: function
- Signature: (obj, ignore)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.get_all_unique_loops

- Kind: function
- Signature: (edges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.get_graph_text_repr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.get_loops_graph

- Kind: function
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.get_refs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GarbageCollectionDebug.saveOptimizedGarbage

- Kind: function
- Signature: (path)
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

- 2026-12-12T22:41:49Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 8 relationships.
