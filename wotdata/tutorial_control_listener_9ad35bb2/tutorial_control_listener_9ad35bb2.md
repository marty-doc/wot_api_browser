# tutorial.control.listener runtime API

- Module: tutorial.control.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:58Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### tutorial.control.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AppLoaderListener", 
    "GuiGlobalSpaceID", 
    "IAppLoader", 
    "absolute_import", 
    "dependency"
  ]
}

### tutorial.control.listener.AppLoaderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_AppLoaderListener__onGUISpaceBeforeEnter", 
    "_AppLoaderListener__onGUISpaceEntered", 
    "_AppLoaderListener__onGUISpaceLeft", 
    "appLoader", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

### tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceEntered

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

### tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceLeft

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

### tutorial.control.listener.AppLoaderListener.start

- Kind: method
- Signature: (self, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

### tutorial.control.listener.AppLoaderListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

### tutorial.control.listener.GuiGlobalSpaceID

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

### tutorial.control.listener.IAppLoader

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

### tutorial.control.listener.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

### tutorial.control.listener.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.control.listener.AppLoaderListener — DECLARES_METHOD → tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener — DECLARES_METHOD → tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceEntered (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener — DECLARES_METHOD → tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceLeft (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener — DECLARES_METHOD → tutorial.control.listener.AppLoaderListener.start (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener — DECLARES_METHOD → tutorial.control.listener.AppLoaderListener.stop (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.listener.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.attachCursor (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.changeSpace (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.createBattle (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.createLobby (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.destroyBattle (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.destroyLobby (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.detachCursor (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.fini (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.getApp (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.getAppStateID (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.getDefBattleApp (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.getSpaceID (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.getWaitingWorker (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.handleKey (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.init (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.showLobby (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.switchAccountEntity (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — DECLARES_METHOD → tutorial.control.listener.IAppLoader.syncCursor (Runtime class dictionary)
- tutorial.control.listener.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.listener — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:58Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
