# story_mode.gui.scaleform.daapi.view.model.video_settings_model runtime API

- Module: story_mode.gui.scaleform.daapi.view.model.video_settings_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:20Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### story_mode.gui.scaleform.daapi.view.model.video_settings_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "INTRO_VIDEO_SETTINGS_PATH", 
    "OUTRO_VIDEO_SETTINGS_PATH", 
    "ResMgr", 
    "SoundEventsModel", 
    "SoundEventsSchema", 
    "SoundModel", 
    "SoundSchema", 
    "VideoModel", 
    "VideoSettingsModel", 
    "absolute_import", 
    "fields", 
    "getIntroVideoSettings", 
    "getOutroVideoSettings", 
    "introVideoSchema", 
    "models", 
    "schemas", 
    "section2dict", 
    "soundEventsSchema", 
    "typing", 
    "validate", 
    "videoSchema"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.INTRO_VIDEO_SETTINGS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.OUTRO_VIDEO_SETTINGS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "story_mode_common.configs.sounds_schema.SoundModel"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "story_mode_common.configs.sounds_schema.SoundSchema"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "group", 
    "start", 
    "state", 
    "stop"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "id", 
    "music", 
    "playSoundOnClose", 
    "videoPath", 
    "vo"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "missions"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.getIntroVideoSettings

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/model/video_settings_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.getOutroVideoSettings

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/model/video_settings_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.soundEventsSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsModel — INHERITS → story_mode_common.configs.sounds_schema.SoundModel (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema — INHERITS → story_mode_common.configs.sounds_schema.SoundSchema (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoSettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — EXPOSES_RUNTIME_INSTANCE → story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema (Instance found in module global namespace)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — IMPORTS → ResMgr (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — IMPORTS → dict2model.validate (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — IMPORTS → section2dict (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:20Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 14 relationships.
