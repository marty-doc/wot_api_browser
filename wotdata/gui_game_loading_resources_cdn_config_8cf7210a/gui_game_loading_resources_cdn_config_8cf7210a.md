# gui.game_loading.resources.cdn.config runtime API

- Module: gui.game_loading.resources.cdn.config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:11Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.cdn.config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ConfigModel", 
    "ConfigSequenceModel", 
    "ConfigSlideModel", 
    "ImageVfxs", 
    "MAX_CONFIG_SEQUENCES_COUNT", 
    "MAX_CONFIG_SEQUENCE_SLIDES_COUNT", 
    "SequenceCohorts", 
    "SequenceOrders", 
    "_logger", 
    "_validateSequenceLifeTime", 
    "_validateSequencesNames", 
    "configSchema", 
    "createConfigModel", 
    "createSequenceModel", 
    "dumpSequenceModel", 
    "exceptions", 
    "fields", 
    "loggers", 
    "schemas", 
    "sequenceSchema", 
    "slideSchema", 
    "typing", 
    "validate"
  ]
}

### gui.game_loading.resources.cdn.config.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "enabled", 
    "sequences"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_loading.resources.cdn.config.ConfigSequenceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "cohorts", 
    "enabled", 
    "finish", 
    "isActive", 
    "minSlidesCountToView", 
    "name", 
    "order", 
    "priority", 
    "slides", 
    "start", 
    "views"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_loading.resources.cdn.config.ConfigSequenceModel.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.config.ConfigSequenceModel"
}

### gui.game_loading.resources.cdn.config.ConfigSequenceModel.minSlidesCountToView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.config.ConfigSequenceModel"
}

### gui.game_loading.resources.cdn.config.ConfigSlideModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_cacheKeysToUrls", 
    "_imageCacheKey", 
    "_langCode", 
    "_localizationCacheKey", 
    "convertToLocal", 
    "historyKey", 
    "image", 
    "isDownloaded", 
    "localization", 
    "urls", 
    "vfx"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_loading.resources.cdn.config.ConfigSlideModel.convertToLocal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.config.ConfigSlideModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fileCache", 
      "minShowTimeSec", 
      "transition"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/models.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.config.ConfigSlideModel.historyKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.config.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.config.ConfigSlideModel.isDownloaded

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.config.ConfigSlideModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/models.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.config.ConfigSlideModel.urls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.config.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.config.ImageVfxs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DUST", 
    "FIRE", 
    "FOG", 
    "RAIN", 
    "SNOW", 
    "SUNSHINE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.game_loading.resources.cdn.config.MAX_CONFIG_SEQUENCES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.config.MAX_CONFIG_SEQUENCE_SLIDES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.config.SequenceCohorts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDefaults"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.resources.cdn.config.SequenceCohorts.getDefaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.config.SequenceCohorts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/consts.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.config.SequenceOrders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RANDOM", 
    "SUBSEQUENTLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.resources.cdn.config._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.game_loading.resources.cdn.config._validateSequenceLifeTime

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/config.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.config._validateSequencesNames

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/config.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.config.createConfigModel

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/config.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.config.createSequenceModel

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/config.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.config.dumpSequenceModel

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/config.py", 
    "first_line": 104, 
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

- gui.game_loading.resources.cdn.config.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.ConfigSequenceModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.config.ConfigSequenceModel.isActive (Runtime property descriptor)
- gui.game_loading.resources.cdn.config.ConfigSequenceModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.config.ConfigSequenceModel.minSlidesCountToView (Runtime property descriptor)
- gui.game_loading.resources.cdn.config.ConfigSequenceModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.ConfigSlideModel — DECLARES_METHOD → gui.game_loading.resources.cdn.config.ConfigSlideModel.convertToLocal (Runtime class dictionary)
- gui.game_loading.resources.cdn.config.ConfigSlideModel — DECLARES_METHOD → gui.game_loading.resources.cdn.config.ConfigSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.config.ConfigSlideModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.config.ConfigSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.config.ConfigSlideModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.config.ConfigSlideModel.urls (Runtime property descriptor)
- gui.game_loading.resources.cdn.config.ConfigSlideModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.ImageVfxs — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.ImageVfxs — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.SequenceCohorts — DECLARES_METHOD → gui.game_loading.resources.cdn.config.SequenceCohorts.getDefaults (Runtime class dictionary)
- gui.game_loading.resources.cdn.config.SequenceCohorts — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.SequenceCohorts — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.SequenceOrders — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.config.SequenceOrders — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.config — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.config — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- gui.game_loading.resources.cdn.config — IMPORTS → dict2model.fields (Runtime module namespace reference)
- gui.game_loading.resources.cdn.config — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- gui.game_loading.resources.cdn.config — IMPORTS → dict2model.validate (Runtime module namespace reference)
- gui.game_loading.resources.cdn.config — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:11Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.
