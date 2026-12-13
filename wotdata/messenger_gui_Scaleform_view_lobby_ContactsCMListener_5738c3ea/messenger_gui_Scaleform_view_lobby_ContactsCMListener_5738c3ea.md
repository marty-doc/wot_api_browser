# messenger.gui.Scaleform.view.lobby.ContactsCMListener runtime API

- Module: messenger.gui.Scaleform.view.lobby.ContactsCMListener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:17Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.view.lobby.ContactsCMListener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ContactsCMListener", 
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "absolute_import", 
    "events"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onCreateContactNote", 
    "_onEditContactNote", 
    "_onEditGroup", 
    "_onRemoveGroup", 
    "startListenContextMenu", 
    "stopListenContextMenu"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onCreateContactNote

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditContactNote

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditGroup

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onRemoveGroup

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.startListenContextMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.stopListenContextMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onCreateContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onRemoveGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.startListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.stopListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addListener (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.fireEvent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeListener (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:17Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
