# helpers.html.templates runtime API

- Module: helpers.html.templates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:18Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### helpers.html.templates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Collection", 
    "DummyTemplate", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "TYPE_CHECKING", 
    "Template", 
    "XMLCollection", 
    "absolute_import", 
    "defaultdict", 
    "html", 
    "unicode"
  ]
}

### helpers.html.templates.Collection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "format", 
    "load", 
    "unload"
  ], 
  "bases": [
    "collections.defaultdict"
  ]
}

### helpers.html.templates.Collection._make

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.Collection.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.Collection.load

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.Collection.unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.Collection"
}

### helpers.html.templates.DummyTemplate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "helpers.html.templates.Template"
  ]
}

### helpers.html.templates.DummyTemplate.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.DummyTemplate"
}

### helpers.html.templates.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.html.templates.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.html.templates.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.html.templates.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.html.templates.Template

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.html.templates.Template.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.Template"
}

### helpers.html.templates.XMLCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_make", 
    "load"
  ], 
  "bases": [
    "helpers.html.templates.Collection"
  ]
}

### helpers.html.templates.XMLCollection._make

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.XMLCollection"
}

### helpers.html.templates.XMLCollection.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.html.templates.XMLCollection"
}

### helpers.html.templates.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### helpers.html.templates.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.html.templates.Collection — DECLARES_METHOD → helpers.html.templates.Collection._make (Runtime class dictionary)
- helpers.html.templates.Collection — DECLARES_METHOD → helpers.html.templates.Collection.format (Runtime class dictionary)
- helpers.html.templates.Collection — DECLARES_METHOD → helpers.html.templates.Collection.load (Runtime class dictionary)
- helpers.html.templates.Collection — DECLARES_METHOD → helpers.html.templates.Collection.unload (Runtime class dictionary)
- helpers.html.templates.Collection — INHERITS → collections.defaultdict (Runtime class __bases__)
- helpers.html.templates.DummyTemplate — DECLARES_METHOD → helpers.html.templates.DummyTemplate.format (Runtime class dictionary)
- helpers.html.templates.DummyTemplate — INHERITS → helpers.html.templates.Template (Runtime class __bases__)
- helpers.html.templates.Template — DECLARES_METHOD → helpers.html.templates.Template.format (Runtime class dictionary)
- helpers.html.templates.Template — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.html.templates.XMLCollection — DECLARES_METHOD → helpers.html.templates.XMLCollection._make (Runtime class dictionary)
- helpers.html.templates.XMLCollection — DECLARES_METHOD → helpers.html.templates.XMLCollection.load (Runtime class dictionary)
- helpers.html.templates.XMLCollection — INHERITS → helpers.html.templates.Collection (Runtime class __bases__)
- helpers.html.templates.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- helpers.html.templates.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- helpers.html.templates — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.html.templates — IMPORTS → helpers.html (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:18Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 16 relationships.
