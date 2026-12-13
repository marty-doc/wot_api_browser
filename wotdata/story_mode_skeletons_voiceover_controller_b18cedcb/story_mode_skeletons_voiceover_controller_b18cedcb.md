# story_mode.skeletons.voiceover_controller runtime API

- Module: story_mode.skeletons.voiceover_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:43Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### story_mode.skeletons.voiceover_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IVoiceoverManager", 
    "absolute_import", 
    "typing"
  ]
}

### story_mode.skeletons.voiceover_controller.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.skeletons.voiceover_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

### story_mode.skeletons.voiceover_controller.IVoiceoverManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "currentCtx", 
    "currentSubtitle", 
    "isPlaying", 
    "playVoiceover", 
    "stopVoiceover"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentSubtitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.playVoiceover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.stopVoiceover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.fini (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.init (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onConnected (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onDisconnected (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onLobbyInited (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IVoiceoverManager.playVoiceover (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager — DECLARES_METHOD → story_mode.skeletons.voiceover_controller.IVoiceoverManager.stopVoiceover (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager — DECLARES_PROPERTY → story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentCtx (Runtime property descriptor)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager — DECLARES_PROPERTY → story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentSubtitle (Runtime property descriptor)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager — DECLARES_PROPERTY → story_mode.skeletons.voiceover_controller.IVoiceoverManager.isPlaying (Runtime property descriptor)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.skeletons.voiceover_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:43Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
