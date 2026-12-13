# tutorial.gui.Scaleform.gui_impl runtime API

- Module: tutorial.gui.Scaleform.gui_impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:03Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### tutorial.gui.Scaleform.gui_impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "GuiGlobalSpaceID", 
    "GuiType", 
    "IAppLoader", 
    "IGuiImpl", 
    "ScaleformGuiImpl", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "typing"
  ]
}

### tutorial.gui.Scaleform.gui_impl.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### tutorial.gui.Scaleform.gui_impl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.Event"
}

### tutorial.gui.Scaleform.gui_impl.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.gui_impl.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.EventManager"
}

### tutorial.gui.Scaleform.gui_impl.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.gui_impl.EventManager"
}

### tutorial.gui.Scaleform.gui_impl.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.EventManager"
}

### tutorial.gui.Scaleform.gui_impl.GuiGlobalSpaceID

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

### tutorial.gui.Scaleform.gui_impl.GuiType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader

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

### tutorial.gui.Scaleform.gui_impl.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IAppLoader"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.IGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.IGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_ScaleformGuiImpl__appLoader", 
    "_ScaleformGuiImpl__onBeforeEnterSpace", 
    "_ScaleformGuiImpl__onComponentDisposed", 
    "_ScaleformGuiImpl__onComponentFound", 
    "_ScaleformGuiImpl__onEffectCompleted", 
    "_ScaleformGuiImpl__onProxyCreated", 
    "_ScaleformGuiImpl__onTriggerActivated", 
    "_ScaleformGuiImpl__setProxy", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound

- Kind: method
- Signature: (self, componentId, viewTutorialId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted

- Kind: method
- Signature: (self, componentId, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated

- Kind: method
- Signature: (self, componentId, triggerId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__setProxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl"
}

### tutorial.gui.Scaleform.gui_impl.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.gui.Scaleform.gui_impl.EventManager — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.EventManager.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.EventManager — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.EventManager.register (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.EventManager — DECLARES_PROPERTY → tutorial.gui.Scaleform.gui_impl.EventManager.hasAnyListener (Runtime property descriptor)
- tutorial.gui.Scaleform.gui_impl.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.Event — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.Event.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.GuiType — INHERITS → enum.IntEnum (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.attachCursor (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.changeSpace (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.createBattle (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.createLobby (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyBattle (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.destroyLobby (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.detachCursor (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.getApp (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.getAppStateID (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefBattleApp (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.getSpaceID (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.getWaitingWorker (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.handleKey (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.showLobby (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.switchAccountEntity (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IAppLoader.syncCursor (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.IGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.IGuiImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl._ScaleformGuiImpl__setProxy (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — DECLARES_METHOD → tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.Scaleform.gui_impl.ScaleformGuiImpl — INHERITS → tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- tutorial.gui.Scaleform.gui_impl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- tutorial.gui.Scaleform.gui_impl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:03Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 62 relationships.
