# gui.Scaleform.daapi.view.common.settings.acoustic_presets runtime API

- Module: gui.Scaleform.daapi.view.common.settings.acoustic_presets
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:40Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.settings.acoustic_presets

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACOUSTICS", 
    "AcousticPresetsPlayer", 
    "BigWorld", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PresetItem", 
    "SoundGroups", 
    "_PRESETS", 
    "_SOUND_DELAY", 
    "absolute_import", 
    "createPlayer", 
    "findFirst", 
    "namedtuple", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.ACOUSTICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTION_PAUSE", 
    "ACTION_PLAY", 
    "ACTION_REPEAT", 
    "SPEAKER_ID_CENTER", 
    "SPEAKER_ID_LEFT", 
    "SPEAKER_ID_LEFT_BACK", 
    "SPEAKER_ID_LEFT_FRONT", 
    "SPEAKER_ID_RIGHT", 
    "SPEAKER_ID_RIGHT_BACK", 
    "SPEAKER_ID_RIGHT_FRONT", 
    "SPEAKER_ID_SUB", 
    "TYPE_ACOUSTICS", 
    "TYPE_ACOUSTIC_20", 
    "TYPE_ACOUSTIC_51", 
    "TYPE_ACOUSTIC_71", 
    "TYPE_AUTO", 
    "TYPE_HEADPHONES", 
    "TYPE_LAPTOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_AcousticPresetsPlayer__clearCallback", 
    "_AcousticPresetsPlayer__handleCallback", 
    "_AcousticPresetsPlayer__hasNextSound", 
    "_AcousticPresetsPlayer__lockView", 
    "_AcousticPresetsPlayer__onSoundStop", 
    "_AcousticPresetsPlayer__playNextSound", 
    "_AcousticPresetsPlayer__playSound", 
    "_AcousticPresetsPlayer__setCallback", 
    "_AcousticPresetsPlayer__stopSound", 
    "_AcousticPresetsPlayer__unlockView", 
    "clear", 
    "click", 
    "pause", 
    "play", 
    "reset", 
    "setupInitState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__clearCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__handleCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__hasNextSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__lockView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__onSoundStop

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__playNextSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__playSound

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__setCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__stopSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__unlockView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pause"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.click

- Kind: method
- Signature: (self, speakerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speakerID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.play

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.setupInitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PresetItem(speakerIDs, soundID)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "soundID", 
    "speakerIDs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem", 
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

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PresetItem object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem", 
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

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PresetItem object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem", 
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

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem.soundID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem"
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem.speakerIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem"
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets._SOUND_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.createPlayer

- Kind: function
- Signature: (view, acousticType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "view", 
      "acousticType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_presets.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_presets.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.Scaleform.daapi.view.common.settings.acoustic_presets.ACOUSTICS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__clearCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__handleCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__hasNextSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__lockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__onSoundStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__playNextSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__stopSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer._AcousticPresetsPlayer__unlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.click (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.pause (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.play (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer.setupInitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.AcousticPresetsPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem.soundID (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem.speakerIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets.PresetItem — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.acoustic_presets — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:40Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 27 relationships.
