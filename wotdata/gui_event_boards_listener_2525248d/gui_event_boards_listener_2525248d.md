# gui.event_boards.listener runtime API

- Module: gui.event_boards.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:33Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.event_boards.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IEventBoardsListener", 
    "ListenersCollection"
  ]
}

### gui.event_boards.listener.IEventBoardsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onUpdateHangarFlag"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.event_boards.listener.IEventBoardsListener.onUpdateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.IEventBoardsListener"
}

### gui.event_boards.listener.ListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_invokeListeners", 
    "_setListenerClass", 
    "addListener", 
    "addMutualListeners", 
    "clear", 
    "getListenersIterator", 
    "hasListener", 
    "removeListener", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

### gui.event_boards.listener.ListenersCollection._invokeListeners

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

### gui.event_boards.listener.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.listener.ListenersCollection"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.event_boards.listener.IEventBoardsListener — DECLARES_METHOD → gui.event_boards.listener.IEventBoardsListener.onUpdateHangarFlag (Runtime class dictionary)
- gui.event_boards.listener.IEventBoardsListener — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.addListener (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.clear (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.hasListener (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.removeListener (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.resume (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — DECLARES_METHOD → gui.event_boards.listener.ListenersCollection.suspend (Runtime class dictionary)
- gui.event_boards.listener.ListenersCollection — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:33Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
