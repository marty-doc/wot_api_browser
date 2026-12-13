# last_stand.skeletons.ls_quests_ui_cache runtime API

- Module: last_stand.skeletons.ls_quests_ui_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:44Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### last_stand.skeletons.ls_quests_ui_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "ILSQuestsUICache", 
    "absolute_import", 
    "typing"
  ]
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController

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

### last_stand.skeletons.ls_quests_ui_cache.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.IGameController"
}

### last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache — DECLARES_METHOD → last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.ls_quests_ui_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:44Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
