# gui.sounds.SoundManager runtime API

- Module: gui.sounds.SoundManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:11Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.sounds.SoundManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GuiSoundsLoader", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "SoundGroups", 
    "SoundManager", 
    "SoundManagerMeta", 
    "_logger", 
    "logging"
  ]
}

### gui.sounds.SoundManager.GuiSoundsLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTROLS", 
    "CONTROLS_DEFAULT", 
    "CONTROLS_OVERRIDES", 
    "CONTROLS_SCHEMAS", 
    "EFFECTS", 
    "SCHEMA_GROUPS", 
    "SCHEMA_SOUNDS", 
    "XML_PATH", 
    "_GuiSoundsLoader__readControlsSounds", 
    "_GuiSoundsLoader__readEffectsSounds", 
    "getControlSound", 
    "getEffectSound", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.GuiSoundsLoader.getControlSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "controlType", 
      "state", 
      "controlID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.GuiSoundsLoader.getEffectSound

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.GuiSoundsLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiSoundsLoader.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.LOG_ERROR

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

### gui.sounds.SoundManager.SoundManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_populate", 
    "playControlSound", 
    "playEffectSound", 
    "soundEventHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta"
  ]
}

### gui.sounds.SoundManager.SoundManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.SoundManager.playControlSound

- Kind: method
- Signature: (self, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "eventType", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.SoundManager.playEffectSound

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.SoundManager.soundEventHandler

- Kind: method
- Signature: (self, soundsTypeSection, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "soundsTypeSection", 
      "state", 
      "eventType", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/SoundManager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager.SoundManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "soundEventHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.sounds.SoundManager.SoundManagerMeta.soundEventHandler

- Kind: method
- Signature: (self, group, state, type, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManagerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "group", 
      "state", 
      "type", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/SoundManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.SoundManager._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.sounds.SoundManager.GuiSoundsLoader — DECLARES_METHOD → gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readControlsSounds (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader — DECLARES_METHOD → gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader — DECLARES_METHOD → gui.sounds.SoundManager.GuiSoundsLoader.getControlSound (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader — DECLARES_METHOD → gui.sounds.SoundManager.GuiSoundsLoader.getEffectSound (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader — DECLARES_METHOD → gui.sounds.SoundManager.GuiSoundsLoader.load (Runtime class dictionary)
- gui.sounds.SoundManager.GuiSoundsLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.SoundManager.SoundManagerMeta — DECLARES_METHOD → gui.sounds.SoundManager.SoundManagerMeta.soundEventHandler (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.sounds.SoundManager.SoundManager — DECLARES_METHOD → gui.sounds.SoundManager.SoundManager._populate (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager — DECLARES_METHOD → gui.sounds.SoundManager.SoundManager.playControlSound (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager — DECLARES_METHOD → gui.sounds.SoundManager.SoundManager.playEffectSound (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager — DECLARES_METHOD → gui.sounds.SoundManager.SoundManager.soundEventHandler (Runtime class dictionary)
- gui.sounds.SoundManager.SoundManager — INHERITS → gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta (Runtime class __bases__)
- gui.sounds.SoundManager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.sounds.SoundManager — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.sounds.SoundManager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:11Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
