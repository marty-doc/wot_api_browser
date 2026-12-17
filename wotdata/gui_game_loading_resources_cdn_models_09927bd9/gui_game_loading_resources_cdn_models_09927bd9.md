# gui.game_loading.resources.cdn.models runtime API

- Module: gui.game_loading.resources.cdn.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:13Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.cdn.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseConfigModel", 
    "CdnCacheDefaultsModel", 
    "CdnCacheParamsModel", 
    "ConfigModel", 
    "ConfigSequenceModel", 
    "ConfigSlideModel", 
    "ImageVfxs", 
    "LocalImageModel", 
    "LocalSequenceModel", 
    "LocalSlideModel", 
    "MIN_SLIDES_COUNT_TO_VIEW", 
    "Optional", 
    "ResMgr", 
    "SequenceCohorts", 
    "Union", 
    "_logger", 
    "datetime", 
    "generateKey", 
    "getClientLanguage", 
    "loggers", 
    "time_utils", 
    "typing"
  ]
}

### gui.game_loading.resources.cdn.models.BaseConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.models.BaseConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.models.BaseConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.models.BaseConfigModel.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.models.BaseConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.models.CdnCacheDefaultsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "minShowTimeSec", 
    "sequence", 
    "transition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "cohort", 
    "configUrl", 
    "isItemsCacheParamsReady", 
    "isReady", 
    "isServerSettingsParamsReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isItemsCacheParamsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isServerSettingsParamsReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/models.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.models.ConfigModel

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

### gui.game_loading.resources.cdn.models.ConfigSequenceModel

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

### gui.game_loading.resources.cdn.models.ConfigSequenceModel.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSequenceModel"
}

### gui.game_loading.resources.cdn.models.ConfigSequenceModel.minSlidesCountToView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSequenceModel"
}

### gui.game_loading.resources.cdn.models.ConfigSlideModel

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

### gui.game_loading.resources.cdn.models.ConfigSlideModel.convertToLocal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel", 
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

### gui.game_loading.resources.cdn.models.ConfigSlideModel.historyKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.models.ConfigSlideModel.isDownloaded

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel", 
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

### gui.game_loading.resources.cdn.models.ConfigSlideModel.urls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.models.ImageVfxs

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

### gui.game_loading.resources.cdn.models.LocalImageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "descriptionText", 
    "imageAbsolutePath", 
    "imageRelativePath", 
    "localizationText", 
    "transition", 
    "vfx"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

### gui.game_loading.resources.cdn.models.LocalSequenceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "minSlidesCountToView", 
    "name", 
    "order", 
    "slides"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.models.LocalSequenceModel.minSlidesCountToView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.LocalSequenceModel"
}

### gui.game_loading.resources.cdn.models.LocalSlideModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_historyKey", 
    "historyKey", 
    "isDownloaded"
  ], 
  "bases": [
    "gui.game_loading.resources.models.LocalImageModel"
  ]
}

### gui.game_loading.resources.cdn.models.LocalSlideModel.historyKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.LocalSlideModel"
}

### gui.game_loading.resources.cdn.models.LocalSlideModel.isDownloaded

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.models.LocalSlideModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/models.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.models.MIN_SLIDES_COUNT_TO_VIEW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.models.SequenceCohorts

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

### gui.game_loading.resources.cdn.models.SequenceCohorts.getDefaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.models.SequenceCohorts", 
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

### gui.game_loading.resources.cdn.models._logger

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

### gui.game_loading.resources.cdn.models.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### gui.game_loading.resources.cdn.models.generateKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.models.getClientLanguage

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 56, 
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

- gui.game_loading.resources.cdn.models.BaseConfigModel — DECLARES_METHOD → gui.game_loading.resources.cdn.models.BaseConfigModel._reprArgs (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.BaseConfigModel — DECLARES_METHOD → gui.game_loading.resources.cdn.models.BaseConfigModel.toDict (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.BaseConfigModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.CdnCacheDefaultsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel — DECLARES_METHOD → gui.game_loading.resources.cdn.models.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isItemsCacheParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isServerSettingsParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ConfigSequenceModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.ConfigSequenceModel.isActive (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.ConfigSequenceModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.ConfigSequenceModel.minSlidesCountToView (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.ConfigSequenceModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ConfigSlideModel — DECLARES_METHOD → gui.game_loading.resources.cdn.models.ConfigSlideModel.convertToLocal (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.ConfigSlideModel — DECLARES_METHOD → gui.game_loading.resources.cdn.models.ConfigSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.ConfigSlideModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.ConfigSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.ConfigSlideModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.ConfigSlideModel.urls (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.ConfigSlideModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ImageVfxs — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ImageVfxs — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.LocalImageModel — INHERITS → gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.LocalSequenceModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.LocalSequenceModel.minSlidesCountToView (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.LocalSequenceModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.LocalSlideModel — DECLARES_METHOD → gui.game_loading.resources.cdn.models.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.LocalSlideModel — DECLARES_PROPERTY → gui.game_loading.resources.cdn.models.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.LocalSlideModel — INHERITS → gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.SequenceCohorts — DECLARES_METHOD → gui.game_loading.resources.cdn.models.SequenceCohorts.getDefaults (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.SequenceCohorts — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.SequenceCohorts — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.datetime — INHERITS → datetime.date (Runtime class __bases__)
- gui.game_loading.resources.cdn.models — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.models — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.game_loading.resources.cdn.models — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.models — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_loading.resources.cdn.models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:13Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 35 relationships.
