# dog_tags_common.components_config runtime API

- Module: dog_tags_common.components_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:07Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### dog_tags_common.components_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ComponentPurpose", 
    "DictIterator", 
    "Enum", 
    "SoftException", 
    "SourceData", 
    "_ComponentConfigAdapter", 
    "absolute_import", 
    "cached_property", 
    "componentConfigAdapter", 
    "defaultdict", 
    "iteritems", 
    "iterkeys", 
    "itertools", 
    "readDogTags", 
    "typing", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ]
}

### dog_tags_common.components_config.ComponentPurpose

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.components_config.DictIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_dict", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.components_config.DictIterator.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.DictIterator.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.DictIterator.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.DictIterator.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.DictIterator.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.DictIterator.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.DictIterator.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.components_config.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.SoftException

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

### dog_tags_common.components_config.SourceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEPRECATED_ONLY", 
    "NON_DEPRECATED_ONLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.components_config._ComponentConfigAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createAllCache", 
    "_createDefaultAnimatedDogTag", 
    "_createGroupByTypeCache", 
    "_createIsDefaultCache", 
    "exists", 
    "getAllComponents", 
    "getComponentById", 
    "getComponentsByPurpose", 
    "getDefaultAnimatedDogTag", 
    "getDefaultComponents", 
    "getDefaultDogTag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.components_config._ComponentConfigAdapter._createAllCache

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter._createDefaultAnimatedDogTag

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter._createGroupByTypeCache

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter._createIsDefaultCache

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter.exists

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter.getAllComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:dog_tags_common.components_config.SourceData>"
    ], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter.getComponentById

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id_val", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:dog_tags_common.components_config.SourceData>"
    ], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter.getComponentsByPurpose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "purpose", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:dog_tags_common.components_config.SourceData>"
    ], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter.getDefaultAnimatedDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter.getDefaultComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:dog_tags_common.components_config.SourceData>"
    ], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config._ComponentConfigAdapter.getDefaultDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/components_config.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.cached_property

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

### dog_tags_common.components_config.componentConfigAdapter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config.defaultdict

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
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### dog_tags_common.components_config.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dog_tags_common.components_config.iterkeys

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
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dog_tags_common.components_config.readDogTags

- Kind: function
- Signature: (xmlPath=scripts/item_defs/dog_tags/dog_tags.xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "scripts/item_defs/dog_tags/dog_tags.xml"
    ], 
    "filename": "scripts/common/dog_tags_common/config/dog_tag_parser.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.components_config.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dog_tags_common.components_config.viewkeys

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
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dog_tags_common.components_config.viewvalues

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

- dog_tags_common.components_config.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.components_config.DictIterator — DECLARES_METHOD → dog_tags_common.components_config.DictIterator.get (Runtime class dictionary)
- dog_tags_common.components_config.DictIterator — DECLARES_METHOD → dog_tags_common.components_config.DictIterator.items (Runtime class dictionary)
- dog_tags_common.components_config.DictIterator — DECLARES_METHOD → dog_tags_common.components_config.DictIterator.iteritems (Runtime class dictionary)
- dog_tags_common.components_config.DictIterator — DECLARES_METHOD → dog_tags_common.components_config.DictIterator.iterkeys (Runtime class dictionary)
- dog_tags_common.components_config.DictIterator — DECLARES_METHOD → dog_tags_common.components_config.DictIterator.itervalues (Runtime class dictionary)
- dog_tags_common.components_config.DictIterator — DECLARES_METHOD → dog_tags_common.components_config.DictIterator.keys (Runtime class dictionary)
- dog_tags_common.components_config.DictIterator — DECLARES_METHOD → dog_tags_common.components_config.DictIterator.values (Runtime class dictionary)
- dog_tags_common.components_config.DictIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.components_config.Enum — DECLARES_METHOD → dog_tags_common.components_config.Enum._convert (Runtime class dictionary)
- dog_tags_common.components_config.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.components_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dog_tags_common.components_config.SourceData — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter._createAllCache (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter._createDefaultAnimatedDogTag (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter._createGroupByTypeCache (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter._createIsDefaultCache (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter.exists (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter.getAllComponents (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter.getComponentById (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter.getComponentsByPurpose (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter.getDefaultAnimatedDogTag (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter.getDefaultComponents (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — DECLARES_METHOD → dog_tags_common.components_config._ComponentConfigAdapter.getDefaultDogTag (Runtime class dictionary)
- dog_tags_common.components_config._ComponentConfigAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.components_config.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.components_config.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dog_tags_common.components_config — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- dog_tags_common.components_config — IMPORTS → itertools (Runtime module namespace reference)
- dog_tags_common.components_config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:07Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 30 relationships.
