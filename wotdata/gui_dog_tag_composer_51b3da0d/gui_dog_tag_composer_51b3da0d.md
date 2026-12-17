# gui.dog_tag_composer runtime API

- Module: gui.dog_tag_composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:02Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.dog_tag_composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AssetSize", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DogTagComposerClient", 
    "Enum", 
    "LANGUAGE_CODE", 
    "R", 
    "SUPPORTED_LANGUAGES", 
    "ViewTypeToImageFolderMap", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "componentConfig", 
    "dogTagComposer", 
    "getLocalizePostfix", 
    "getResourceRoot", 
    "logging", 
    "typing"
  ]
}

### gui.dog_tag_composer.AssetSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BIG", 
    "MINI", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.dog_tag_composer.ComponentPurpose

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

### gui.dog_tag_composer.ComponentViewType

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

### gui.dog_tag_composer.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.ComponentViewType", 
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

### gui.dog_tag_composer.DogTagComposerClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MAX_NAME_LENGTH", 
    "getAnimationSrc", 
    "getBottomPlateImage", 
    "getComponentDescription", 
    "getComponentImage", 
    "getComponentImageFullPath", 
    "getComponentTitle", 
    "getComponentTitleRes", 
    "getComponentType", 
    "getDefaultBackgroundImageFullPath", 
    "getPurposeGroupRes", 
    "getPurposeRes", 
    "getPurposeTooltipRes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.dog_tag_composer.DogTagComposerClient.getAnimationSrc

- Kind: method
- Signature: (animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "animation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getBottomPlateImage

- Kind: method
- Signature: (backgroundId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "backgroundId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getComponentDescription

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getComponentImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "componentId", 
      "grade", 
      "localized"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "componentId", 
      "grade"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getComponentTitle

- Kind: method
- Signature: (cls, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getComponentTitleRes

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getComponentType

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "componentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Kind: method
- Signature: (size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "purposeGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getPurposeRes

- Kind: method
- Signature: (purpose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "purpose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.DogTagComposerClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "purposeGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.Enum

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

### gui.dog_tag_composer.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.dog_tag_composer.Enum", 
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

### gui.dog_tag_composer.LANGUAGE_CODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.dog_tag_composer._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.dog_tag_composer.componentConfig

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

### gui.dog_tag_composer.dogTagComposer

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.dog_tag_composer.DogTagComposerClient"
}

### gui.dog_tag_composer.getLocalizePostfix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.dog_tag_composer.getResourceRoot

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/dog_tag_composer.py", 
    "first_line": 32, 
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

- gui.dog_tag_composer.AssetSize — INHERITS → enum.Enum (Runtime class __bases__)
- gui.dog_tag_composer.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- gui.dog_tag_composer.ComponentViewType — DECLARES_METHOD → gui.dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.dog_tag_composer.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.dog_tag_composer.DogTagComposerClient — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.dog_tag_composer.Enum — DECLARES_METHOD → gui.dog_tag_composer.Enum._convert (Runtime class dictionary)
- gui.dog_tag_composer.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → gui.dog_tag_composer.DogTagComposerClient (Instance found in module global namespace)
- gui.dog_tag_composer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.dog_tag_composer — IMPORTS → logging (Runtime module namespace reference)
- gui.dog_tag_composer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:02Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
