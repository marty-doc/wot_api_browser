# gui.sounds.sound_systems.wwise_system runtime API

- Module: gui.sounds.sound_systems.wwise_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:52Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.sounds.sound_systems.wwise_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "SPEAKERS_CONFIG", 
    "Sound", 
    "SoundSystemAbstract", 
    "SoundSystems", 
    "WWISE", 
    "WWISESoundSystem", 
    "_BATTLE", 
    "_BATTLE_LOADING", 
    "_BATTLE_RESULT", 
    "_EnvironmentListNode", 
    "_EnvironmentStatesSubSys", 
    "_LAPTOP_SOUND_PRESET", 
    "_LOBBY", 
    "_LOGIN", 
    "_QUEUE", 
    "_envTransition"
  ]
}

### gui.sounds.sound_systems.wwise_system.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.sound_systems.wwise_system.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.sound_systems.wwise_system.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.sound_systems.wwise_system.SPEAKERS_CONFIG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTO_DETECTION", 
    "RANGE", 
    "SPEAKER_SETUP_2_0", 
    "SPEAKER_SETUP_5_1", 
    "SPEAKER_SETUP_7_1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "disableDynamicPreset", 
    "enableDynamicPreset", 
    "fini", 
    "getID", 
    "getSystemSpeakersPresetID", 
    "getUserSpeakersPresetID", 
    "init", 
    "isMSR", 
    "onEnvStart", 
    "onEnvStop", 
    "sendGlobalEvent", 
    "setBassBoost", 
    "setSoundSystem", 
    "setUserSpeakersPresetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.disableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.enableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getSystemSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getUserSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.isMSR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStart

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStop

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.sendGlobalEvent

- Kind: method
- Signature: (self, eventName, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setBassBoost

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setSoundSystem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setUserSpeakersPresetID

- Kind: method
- Signature: (self, presetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

### gui.sounds.sound_systems.wwise_system.SoundSystems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "UNKNOWN", 
    "WWISE", 
    "getUserName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.sound_systems.wwise_system.SoundSystems.getUserName

- Kind: method
- Signature: (cls, sysID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystems"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "disableDynamicPreset", 
    "enableDynamicPreset", 
    "getID", 
    "getSystemSpeakersPresetID", 
    "getUserSpeakersPresetID", 
    "isMSR", 
    "onEnvStart", 
    "onEnvStop", 
    "sendGlobalEvent", 
    "setBassBoost", 
    "setSoundSystem", 
    "setUserSpeakersPresetID"
  ], 
  "bases": [
    "gui.sounds.abstract.SoundSystemAbstract"
  ]
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.disableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.enableDynamicPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getSystemSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getUserSpeakersPresetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.isMSR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStart

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStop

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.sendGlobalEvent

- Kind: method
- Signature: (self, eventName, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setBassBoost

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setSoundSystem

- Kind: method
- Signature: (self, soundSystemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setUserSpeakersPresetID

- Kind: method
- Signature: (self, presetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

### gui.sounds.sound_systems.wwise_system._BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.sounds.sound_systems.wwise_system._BATTLE_LOADING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.sounds.sound_systems.wwise_system._BATTLE_RESULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_EnvironmentListNode__cbkID", 
    "_EnvironmentListNode__enterState", 
    "_EnvironmentListNode__envID", 
    "_EnvironmentListNode__environment", 
    "_EnvironmentListNode__exitState", 
    "_EnvironmentListNode__next", 
    "_EnvironmentListNode__prev", 
    "_EnvironmentListNode__setEnterState", 
    "_EnvironmentListNode__setExitState", 
    "popEnv", 
    "pushEnv", 
    "setDelayedEnter", 
    "setNext", 
    "setPrev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setEnterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setExitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.popEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.pushEnv

- Kind: method
- Signature: (self, nextNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setDelayedEnter

- Kind: method
- Signature: (self, prevID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setNext

- Kind: method
- Signature: (self, nextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setPrev

- Kind: method
- Signature: (self, prevState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_envStateDefs", 
    "onEnvStart", 
    "onEnvStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStart

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys"
}

### gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStop

- Kind: method
- Signature: (self, newEnvironment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys"
}

### gui.sounds.sound_systems.wwise_system._LAPTOP_SOUND_PRESET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.sounds.sound_systems.wwise_system._LOBBY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.sounds.sound_systems.wwise_system._LOGIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.sounds.sound_systems.wwise_system._QUEUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.sounds.sound_systems.wwise_system.SPEAKERS_CONFIG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.disableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.enableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.fini (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getSystemSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.init (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.isMSR (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStart (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStop (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.sendGlobalEvent (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setBassBoost (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setSoundSystem (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system.SoundSystems — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.SoundSystems.getUserName (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystems — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.disableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.enableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getSystemSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.isMSR (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStart (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStop (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.sendGlobalEvent (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setBassBoost (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setSoundSystem (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem — INHERITS → gui.sounds.abstract.SoundSystemAbstract (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setEnterState (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setExitState (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentListNode.popEnv (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentListNode.pushEnv (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setDelayedEnter (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setNext (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setPrev (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStart (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys — DECLARES_METHOD → gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStop (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.sounds.sound_systems.wwise_system — IMPORTS → Sound (Runtime module namespace reference)
- gui.sounds.sound_systems.wwise_system — IMPORTS → WWISE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:52Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 45 relationships.
