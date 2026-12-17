# dog_tags_common.player_dog_tag runtime API

- Module: dog_tags_common.player_dog_tag
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:09Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### dog_tags_common.player_dog_tag

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ComponentViewType", 
    "DisplayableDogTag", 
    "DogTagComponent", 
    "PlayerDogTag", 
    "SoftException", 
    "absolute_import", 
    "componentConfigAdapter", 
    "typing", 
    "viewvalues"
  ]
}

### dog_tags_common.player_dog_tag.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.player_dog_tag.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.ComponentViewType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.DisplayableDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.player_dog_tag.DisplayableDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dtDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.DisplayableDogTag.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.DisplayableDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.DisplayableDogTag.getNickName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.DisplayableDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.DogTagComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "compId", 
    "componentDefinition", 
    "grade", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.player_dog_tag.DogTagComponent.compId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

### dog_tags_common.player_dog_tag.DogTagComponent.componentDefinition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

### dog_tags_common.player_dog_tag.DogTagComponent.grade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

### dog_tags_common.player_dog_tag.DogTagComponent.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dog_tags_common.player_dog_tag.DogTagComponent"
}

### dog_tags_common.player_dog_tag.PlayerDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dog_tags_common.player_dog_tag.PlayerDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dtDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.PlayerDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.PlayerDogTag.getComponentIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.PlayerDogTag.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dog_tags_common.player_dog_tag.PlayerDogTag", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/player_dog_tag.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dog_tags_common.player_dog_tag.SoftException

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

### dog_tags_common.player_dog_tag.componentConfigAdapter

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

### dog_tags_common.player_dog_tag.viewvalues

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

- dog_tags_common.player_dog_tag.ComponentViewType — DECLARES_METHOD → dog_tags_common.player_dog_tag.ComponentViewType.getTabIdx (Runtime class dictionary)
- dog_tags_common.player_dog_tag.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.player_dog_tag.DisplayableDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.DisplayableDogTag.fromDict (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DisplayableDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.DisplayableDogTag.getClanTag (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DisplayableDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DisplayableDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.DisplayableDogTag.getNickName (Runtime class dictionary)
- dog_tags_common.player_dog_tag.DisplayableDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.player_dog_tag.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.player_dog_tag.DogTagComponent.compId (Runtime property descriptor)
- dog_tags_common.player_dog_tag.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.player_dog_tag.DogTagComponent.componentDefinition (Runtime property descriptor)
- dog_tags_common.player_dog_tag.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.player_dog_tag.DogTagComponent.grade (Runtime property descriptor)
- dog_tags_common.player_dog_tag.DogTagComponent — DECLARES_PROPERTY → dog_tags_common.player_dog_tag.DogTagComponent.value (Runtime property descriptor)
- dog_tags_common.player_dog_tag.DogTagComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.player_dog_tag.PlayerDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.PlayerDogTag.fromDict (Runtime class dictionary)
- dog_tags_common.player_dog_tag.PlayerDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.PlayerDogTag.getComponentByType (Runtime class dictionary)
- dog_tags_common.player_dog_tag.PlayerDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.PlayerDogTag.getComponentIter (Runtime class dictionary)
- dog_tags_common.player_dog_tag.PlayerDogTag — DECLARES_METHOD → dog_tags_common.player_dog_tag.PlayerDogTag.toDict (Runtime class dictionary)
- dog_tags_common.player_dog_tag.PlayerDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- dog_tags_common.player_dog_tag.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dog_tags_common.player_dog_tag — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- dog_tags_common.player_dog_tag — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:09Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
