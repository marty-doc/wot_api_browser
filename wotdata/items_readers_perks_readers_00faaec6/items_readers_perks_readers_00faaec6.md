# items.readers.perks_readers runtime API

- Module: items.readers.perks_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:29Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### items.readers.perks_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "OrderedDict", 
    "PERKS_READERS", 
    "Perk", 
    "PerkArgument", 
    "PerkTags", 
    "ResMgr", 
    "_readPerkArguments", 
    "_readPerkItem", 
    "_readPerksCacheFromXMLSection", 
    "_xml", 
    "absolute_import", 
    "lmap", 
    "os", 
    "perks_constants", 
    "readPerksCacheFromXML", 
    "typing"
  ]
}

### items.readers.perks_readers.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### items.readers.perks_readers.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.readers.perks_readers.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.Perk

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "defaultBlockSettings", 
    "flags", 
    "getArgBonusByLevel", 
    "id", 
    "isAutoperk"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.perks_readers.Perk.getArgBonusByLevel

- Kind: method
- Signature: (self, argName, perkLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.Perk", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "argName", 
      "perkLevel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.Perk.isAutoperk

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.perks_readers.Perk"
}

### items.readers.perks_readers.PerkArgument

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PerkArgument(value, postValues)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "postValues", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.perks_readers.PerkArgument._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.PerkArgument", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.PerkArgument._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PerkArgument object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.PerkArgument", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.PerkArgument._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PerkArgument object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.PerkArgument", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.readers.perks_readers.PerkArgument.postValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.perks_readers.PerkArgument"
}

### items.readers.perks_readers.PerkArgument.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.perks_readers.PerkArgument"
}

### items.readers.perks_readers.PerkTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AUTOPERK", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.perks_readers.PerkTags.pack

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.perks_readers.PerkTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_constants.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers._readPerkArguments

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
    "filename": "scripts/common/items/readers/perks_readers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers._readPerkItem

- Kind: function
- Signature: (xmlCtx, section, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/perks_readers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers._readPerksCacheFromXMLSection

- Kind: function
- Signature: (xmlCtx, section, sectionName, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "sectionName", 
      "storage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/perks_readers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.perks_readers.lmap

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

### items.readers.perks_readers.readPerksCacheFromXML

- Kind: function
- Signature: (cache, folder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cache", 
      "folder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/perks_readers.py", 
    "first_line": 57, 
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

- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.clear (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.copy (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.fromkeys (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.items (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.iteritems (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.iterkeys (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.itervalues (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.keys (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.move_to_end (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.pop (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.popitem (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.setdefault (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.update (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — DECLARES_METHOD → items.readers.perks_readers.OrderedDict.values (Runtime class dictionary)
- items.readers.perks_readers.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.readers.perks_readers.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- items.readers.perks_readers.PerkArgument — DECLARES_METHOD → items.readers.perks_readers.PerkArgument._asdict (Runtime class dictionary)
- items.readers.perks_readers.PerkArgument — DECLARES_METHOD → items.readers.perks_readers.PerkArgument._make (Runtime class dictionary)
- items.readers.perks_readers.PerkArgument — DECLARES_METHOD → items.readers.perks_readers.PerkArgument._replace (Runtime class dictionary)
- items.readers.perks_readers.PerkArgument — DECLARES_PROPERTY → items.readers.perks_readers.PerkArgument.postValues (Runtime property descriptor)
- items.readers.perks_readers.PerkArgument — DECLARES_PROPERTY → items.readers.perks_readers.PerkArgument.value (Runtime property descriptor)
- items.readers.perks_readers.PerkArgument — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.perks_readers.PerkTags — DECLARES_METHOD → items.readers.perks_readers.PerkTags.pack (Runtime class dictionary)
- items.readers.perks_readers.PerkTags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.perks_readers.Perk — DECLARES_METHOD → items.readers.perks_readers.Perk.getArgBonusByLevel (Runtime class dictionary)
- items.readers.perks_readers.Perk — DECLARES_PROPERTY → items.readers.perks_readers.Perk.isAutoperk (Runtime property descriptor)
- items.readers.perks_readers.Perk — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.perks_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.perks_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.perks_readers — IMPORTS → items.components.perks_constants (Runtime module namespace reference)
- items.readers.perks_readers — IMPORTS → os (Runtime module namespace reference)
- items.readers.perks_readers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:29Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 32 relationships.
