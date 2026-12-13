# objgraph runtime API

- Module: objgraph
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:48Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### objgraph

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "IS_INTERACTIVE", 
    "InstanceType", 
    "StringIO", 
    "_edge_label", 
    "_find_chain", 
    "_get_obj_type", 
    "_gradient", 
    "_is_identifier", 
    "_isinstance", 
    "_long_typename", 
    "_name_or_repr", 
    "_obj_label", 
    "_obj_node_id", 
    "_present_graph", 
    "_program_in_path", 
    "_quote", 
    "_safe_repr", 
    "_short_repr", 
    "_short_typename", 
    "_show_graph", 
    "absolute_import", 
    "at", 
    "at_addrs", 
    "by_type", 
    "codecs", 
    "collections", 
    "count", 
    "division", 
    "find_backref_chain", 
    "find_ref_chain", 
    "gc", 
    "get_leaking_objects", 
    "get_new_ids", 
    "growth", 
    "inspect", 
    "is_proper_module", 
    "iteritems", 
    "itertools", 
    "most_common_types", 
    "operator", 
    "os", 
    "print_function", 
    "re", 
    "show_backrefs", 
    "show_chain", 
    "show_growth", 
    "show_most_common_types", 
    "show_refs", 
    "subprocess", 
    "sys", 
    "tempfile", 
    "types", 
    "typestats"
  ]
}

### objgraph.IS_INTERACTIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### objgraph.InstanceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instance(class[, dict])

Create an instance without calling its __init__() method.
The class must be a classic class.
If present, dict must be a dictionary or None.

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### objgraph.StringIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### objgraph.StringIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO"
}

### objgraph._edge_label

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._find_chain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._get_obj_type

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._gradient

- Kind: function
- Signature: (start_color, end_color, depth, max_depth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._is_identifier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true
}

### objgraph._isinstance

- Kind: function
- Signature: (object, classinfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._long_typename

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._name_or_repr

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._obj_label

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._obj_node_id

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._present_graph

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._program_in_path

- Kind: function
- Signature: (program)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._quote

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._safe_repr

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._short_repr

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._short_typename

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph._show_graph

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.at

- Kind: function
- Signature: (addr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.at_addrs

- Kind: function
- Signature: (address_set)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.by_type

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.count

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.find_backref_chain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.find_ref_chain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.get_leaking_objects

- Kind: function
- Signature: (objects=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.get_new_ids

- Kind: function
- Signature: (skip_update=False, limit=10, sortby=deltas, shortnames=, file=, _state={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.growth

- Kind: function
- Signature: (limit=10, peak_stats={}, shortnames=True, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.is_proper_module

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.most_common_types

- Kind: function
- Signature: (limit=10, objects=, shortnames=True, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.show_backrefs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.show_chain

- Kind: function
- Signature: (*chains, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.show_growth

- Kind: function
- Signature: (limit=10, peak_stats=, shortnames=True, file=, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.show_most_common_types

- Kind: function
- Signature: (limit=10, objects=, shortnames=True, file=, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.show_refs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### objgraph.typestats

- Kind: function
- Signature: (objects=, shortnames=True, filter=)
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

- objgraph.InstanceType — INHERITS → __builtin__.object (Runtime class __bases__)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.close (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.flush (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.getvalue (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.isatty (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.next (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.read (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.readline (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.readlines (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.seek (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.tell (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.truncate (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.write (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.writelines (Runtime class dictionary)
- objgraph — IMPORTS → codecs (Runtime module namespace reference)
- objgraph — IMPORTS → collections (Runtime module namespace reference)
- objgraph — IMPORTS → gc (Runtime module namespace reference)
- objgraph — IMPORTS → inspect (Runtime module namespace reference)
- objgraph — IMPORTS → itertools (Runtime module namespace reference)
- objgraph — IMPORTS → operator (Runtime module namespace reference)
- objgraph — IMPORTS → os (Runtime module namespace reference)
- objgraph — IMPORTS → re (Runtime module namespace reference)
- objgraph — IMPORTS → subprocess (Runtime module namespace reference)
- objgraph — IMPORTS → sys (Runtime module namespace reference)
- objgraph — IMPORTS → tempfile (Runtime module namespace reference)
- objgraph — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:48Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 26 relationships.
