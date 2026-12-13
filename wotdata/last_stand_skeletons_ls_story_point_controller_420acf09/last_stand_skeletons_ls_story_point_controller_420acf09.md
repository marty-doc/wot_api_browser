# last_stand.skeletons.ls_story_point_controller runtime API

- Module: last_stand.skeletons.ls_story_point_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:44Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### last_stand.skeletons.ls_story_point_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IGameController", 
    "ILSStoryPointController", 
    "absolute_import"
  ]
}

### last_stand.skeletons.ls_story_point_controller.IGameController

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

### last_stand.skeletons.ls_story_point_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FIRST_STORY_POINT_INDEX", 
    "getIndex", 
    "getStoryPointIDByIndex", 
    "getStoryPointsCount", 
    "isStoryPointReceived", 
    "onStoryPointStatusUpdated", 
    "selectedStoryPointID", 
    "storyPoints"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getIndex

- Kind: method
- Signature: (self, storyPointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived

- Kind: method
- Signature: (self, storyPointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.storyPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getIndex (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController — DECLARES_METHOD → last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController — DECLARES_PROPERTY → last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID (Runtime property descriptor)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController — DECLARES_PROPERTY → last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.storyPoints (Runtime property descriptor)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:44Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
