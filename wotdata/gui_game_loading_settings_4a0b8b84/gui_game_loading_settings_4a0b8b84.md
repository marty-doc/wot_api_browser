# gui.game_loading.settings runtime API

- Module: gui.game_loading.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:15Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.game_loading.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CdnCacheDefaultsModel", 
    "ContentState", 
    "DEFAULT_LOGIN_NEXT_SLIDE_DURATION", 
    "DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC", 
    "DEFAULT_SLIDE_DURATION", 
    "DEFAULT_SLIDE_TRANSITION_DURATION", 
    "DEFAULT_TAG", 
    "GameLoadingSettings", 
    "ImageVfxs", 
    "ImageViewSettingsModel", 
    "InfoStyles", 
    "LoadingMilestoneModel", 
    "LoadingTypes", 
    "LocalSequenceModel", 
    "LocalSlideModel", 
    "LogoModel", 
    "Milestones", 
    "MilestonesTypes", 
    "ProgressSettingsModel", 
    "SequenceOrders", 
    "SoftException", 
    "StatusTextModel", 
    "_logger", 
    "getClientLanguage", 
    "loggers", 
    "makeString", 
    "typing"
  ]
}

### gui.game_loading.settings.CdnCacheDefaultsModel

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

### gui.game_loading.settings.ContentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INVISIBLE", 
    "VISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_loading.settings.ContentState.values

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.ContentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/const.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.DEFAULT_LOGIN_NEXT_SLIDE_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.settings.DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.settings.DEFAULT_SLIDE_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.settings.DEFAULT_SLIDE_TRANSITION_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.settings.DEFAULT_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_loading.settings.GameLoadingSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ageRatingPath", 
    "_getAgeRatingPath", 
    "_getLoadingTypeSection", 
    "_getStateViewSettings", 
    "_lang", 
    "_settings", 
    "getCdnCacheDefaults", 
    "getClientLoadingStateViewSettings", 
    "getLoginNextSlideDuration", 
    "getLoginStateViewSettings", 
    "getLogos", 
    "getPlayerLoadingStateViewSettings", 
    "getProgressMilestones", 
    "getProgressSettingsByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.settings.GameLoadingSettings._getAgeRatingPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings._getLoadingTypeSection

- Kind: method
- Signature: (self, loadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings._getStateViewSettings

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getCdnCacheDefaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getClientLoadingStateViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getLoginNextSlideDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getLoginStateViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getLogos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getPlayerLoadingStateViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getProgressMilestones

- Kind: method
- Signature: (self, loadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.GameLoadingSettings.getProgressSettingsByType

- Kind: method
- Signature: (self, loadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.settings.ImageVfxs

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

### gui.game_loading.settings.ImageViewSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.settings.InfoStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHINA", 
    "DEFAULT", 
    "KOREA", 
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

### gui.game_loading.settings.LoadingMilestoneModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "forceApply", 
    "name", 
    "percent", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.settings.LoadingTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT", 
    "PLAYER", 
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

### gui.game_loading.settings.LocalSequenceModel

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

### gui.game_loading.settings.LocalSequenceModel.minSlidesCountToView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.settings.LocalSequenceModel"
}

### gui.game_loading.settings.LocalSlideModel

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

### gui.game_loading.settings.LocalSlideModel.historyKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.settings.LocalSlideModel"
}

### gui.game_loading.settings.LocalSlideModel.isDownloaded

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.settings.LocalSlideModel", 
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

### gui.game_loading.settings.LogoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "info", 
    "infoStyle", 
    "showCopyright", 
    "showVersion", 
    "transition", 
    "type"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

### gui.game_loading.settings.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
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

### gui.game_loading.settings.MilestonesTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "STANDARD", 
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

### gui.game_loading.settings.ProgressSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "limitPercent", 
    "minTickTimeSec", 
    "startPercent", 
    "ticksInProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.settings.SequenceOrders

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

### gui.game_loading.settings.SoftException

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

### gui.game_loading.settings.StatusTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "text"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

### gui.game_loading.settings._logger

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

### gui.game_loading.settings.getClientLanguage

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

### gui.game_loading.settings.makeString

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.settings.CdnCacheDefaultsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.ContentState — DECLARES_METHOD → gui.game_loading.settings.ContentState.values (Runtime class dictionary)
- gui.game_loading.settings.ContentState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings._getAgeRatingPath (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings._getLoadingTypeSection (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings._getStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getCdnCacheDefaults (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getClientLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getLoginNextSlideDuration (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getLoginStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getLogos (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getPlayerLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getProgressMilestones (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.settings.GameLoadingSettings.getProgressSettingsByType (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.ImageVfxs — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.ImageVfxs — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.ImageViewSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.InfoStyles — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.InfoStyles — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.LoadingMilestoneModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.LoadingTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.LoadingTypes — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.LocalSequenceModel — DECLARES_PROPERTY → gui.game_loading.settings.LocalSequenceModel.minSlidesCountToView (Runtime property descriptor)
- gui.game_loading.settings.LocalSequenceModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.LocalSlideModel — DECLARES_METHOD → gui.game_loading.settings.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.settings.LocalSlideModel — DECLARES_PROPERTY → gui.game_loading.settings.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.settings.LocalSlideModel — INHERITS → gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.settings.LogoModel — INHERITS → gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.settings.MilestonesTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.MilestonesTypes — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.ProgressSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.SequenceOrders — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.SequenceOrders — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.settings.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.game_loading.settings.StatusTextModel — INHERITS → gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.settings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.settings — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:15Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 41 relationships.
