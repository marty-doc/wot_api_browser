# dog_tags_common.components_config runtime API

- Module: dog_tags_common.components_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:12Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### dog_tags_common.components_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 18, 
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
  "attribute_count": 16, 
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
  "owner_class": "dog_tags_common.components_config.DictIterator"
}

### dog_tags_common.components_config.DictIterator.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator"
}

### dog_tags_common.components_config.DictIterator.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator"
}

### dog_tags_common.components_config.DictIterator.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator"
}

### dog_tags_common.components_config.DictIterator.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator"
}

### dog_tags_common.components_config.DictIterator.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator"
}

### dog_tags_common.components_config.DictIterator.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config.DictIterator"
}

### dog_tags_common.components_config.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "dog_tags_common.components_config.Enum"
}

### dog_tags_common.components_config.SoftException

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

### dog_tags_common.components_config.SourceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 16, 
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
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter._createDefaultAnimatedDogTag

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter._createGroupByTypeCache

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter._createIsDefaultCache

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter.exists

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter.getAllComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter.getComponentById

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter.getComponentsByPurpose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter.getDefaultAnimatedDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter.getDefaultComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config._ComponentConfigAdapter.getDefaultDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### dog_tags_common.components_config.cached_property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 9, 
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
  "callable": true
}

### dog_tags_common.components_config.iterkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.components_config.readDogTags

- Kind: function
- Signature: (xmlPath=scripts/item_defs/dog_tags/dog_tags.xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.components_config.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.components_config.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.components_config.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- 2026-12-12T22:40:12Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 30 relationships.
