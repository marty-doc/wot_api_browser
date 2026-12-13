# gui.sounds.ViewSoundManager runtime API

- Module: gui.sounds.ViewSoundManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:53Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.sounds.ViewSoundManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GuiGlobalSpaceID", 
    "IAppLoader", 
    "LOG_WARNING", 
    "SoundGroups", 
    "WWISE", 
    "_ViewSoundsManager", 
    "dependency"
  ]
}

### gui.sounds.ViewSoundManager.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ViewSoundManager.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ViewSoundManager.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager.IAppLoader"
}

### gui.sounds.ViewSoundManager.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.sounds.ViewSoundManager._ViewSoundsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewSoundsManager__invalidatePriority", 
    "_ViewSoundsManager__setStates", 
    "_ViewSoundsManager__stopAllSounds", 
    "clear", 
    "isSoundPlaying", 
    "isUsed", 
    "playInstantSound", 
    "playSound", 
    "register", 
    "setRTPC", 
    "setState", 
    "startSpace", 
    "stopSound", 
    "unregister"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ViewSoundManager._ViewSoundsManager._ViewSoundsManager__invalidatePriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager._ViewSoundsManager__setStates

- Kind: method
- Signature: (self, states)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager._ViewSoundsManager__stopAllSounds

- Kind: method
- Signature: (self, stopPersistent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.isSoundPlaying

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.isUsed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.playInstantSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.playSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.register

- Kind: method
- Signature: (self, consumerID, soundSpaceSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.setRTPC

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.setState

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.startSpace

- Kind: method
- Signature: (self, spaceSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.stopSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

### gui.sounds.ViewSoundManager._ViewSoundsManager.unregister

- Kind: method
- Signature: (self, consumerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ViewSoundManager._ViewSoundsManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.sounds.ViewSoundManager.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.attachCursor (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.changeSpace (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.createBattle (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.createLobby (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.detachCursor (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.fini (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.getApp (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.handleKey (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.init (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.showLobby (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — DECLARES_METHOD → gui.sounds.ViewSoundManager.IAppLoader.syncCursor (Runtime class dictionary)
- gui.sounds.ViewSoundManager.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager._ViewSoundsManager__invalidatePriority (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager._ViewSoundsManager__setStates (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager._ViewSoundsManager__stopAllSounds (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.clear (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.isSoundPlaying (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.playInstantSound (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.playSound (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.register (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.setRTPC (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.setState (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.startSpace (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.stopSound (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_METHOD → gui.sounds.ViewSoundManager._ViewSoundsManager.unregister (Runtime class dictionary)
- gui.sounds.ViewSoundManager._ViewSoundsManager — DECLARES_PROPERTY → gui.sounds.ViewSoundManager._ViewSoundsManager.isUsed (Runtime property descriptor)
- gui.sounds.ViewSoundManager._ViewSoundsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ViewSoundManager — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.sounds.ViewSoundManager — IMPORTS → WWISE (Runtime module namespace reference)
- gui.sounds.ViewSoundManager — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:53Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 39 relationships.
