# gui.sounds.SoundManager runtime API

- Module: gui.sounds.SoundManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:52Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.sounds.SoundManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 18, 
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
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

### gui.sounds.SoundManager.GuiSoundsLoader._GuiSoundsLoader__readEffectsSounds

- Kind: method
- Signature: (self, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

### gui.sounds.SoundManager.GuiSoundsLoader.getControlSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

### gui.sounds.SoundManager.GuiSoundsLoader.getEffectSound

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

### gui.sounds.SoundManager.GuiSoundsLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.GuiSoundsLoader"
}

### gui.sounds.SoundManager.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.SoundManager.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.SoundManager.SoundManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

### gui.sounds.SoundManager.SoundManager.playControlSound

- Kind: method
- Signature: (self, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

### gui.sounds.SoundManager.SoundManager.playEffectSound

- Kind: method
- Signature: (self, effectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

### gui.sounds.SoundManager.SoundManager.soundEventHandler

- Kind: method
- Signature: (self, soundsTypeSection, state, eventType, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.SoundManager.SoundManager"
}

### gui.sounds.SoundManager.SoundManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.sounds.SoundManager.SoundManagerMeta"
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

- 2026-12-13T12:30:52Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
