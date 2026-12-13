# gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:29Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AbstractWindowView", 
    "IGlobalListener", 
    "MESSENGER_VIEW_ALIAS", 
    "PrebattlesListWindow", 
    "absolute_import", 
    "events_dispatcher"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.MESSENGER_VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "chat", 
    "onWindowClose", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.chat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.MESSENGER_VIEW_ALIAS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.chat (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow — IMPORTS → messenger.gui.events_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:29Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 21 relationships.
