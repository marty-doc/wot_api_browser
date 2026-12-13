# gameplay.observers runtime API

- Module: gameplay.observers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:48Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gameplay.observers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseStateObserver", 
    "BlockingStateClearObserver", 
    "BlockingStateMixin", 
    "absolute_import", 
    "defaultdict"
  ]
}

### gameplay.observers.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.observers.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

### gameplay.observers.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

### gameplay.observers.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

### gameplay.observers.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

### gameplay.observers.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BaseStateObserver"
}

### gameplay.observers.BlockingStateClearObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gameplay.observers.BlockingStateClearObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

### gameplay.observers.BlockingStateClearObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

### gameplay.observers.BlockingStateClearObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

### gameplay.observers.BlockingStateClearObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateClearObserver"
}

### gameplay.observers.BlockingStateMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_Blocker", 
    "addEnterBlocker", 
    "addExitBlocker", 
    "blockerClearLifetimeStateID", 
    "clearBlockers", 
    "enterBlockersSatisfied", 
    "exitBlockersSatisfied", 
    "waitEnterBlockersSatisfied", 
    "waitExitBlockersSatisfied"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.observers.BlockingStateMixin.addEnterBlocker

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.BlockingStateMixin.addExitBlocker

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.BlockingStateMixin.blockerClearLifetimeStateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.BlockingStateMixin.clearBlockers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.BlockingStateMixin.enterBlockersSatisfied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.BlockingStateMixin.exitBlockersSatisfied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.BlockingStateMixin.waitEnterBlockersSatisfied

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.BlockingStateMixin.waitExitBlockersSatisfied

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.observers.BlockingStateMixin"
}

### gameplay.observers.defaultdict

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

- gameplay.observers.BaseStateObserver — DECLARES_METHOD → gameplay.observers.BaseStateObserver.clear (Runtime class dictionary)
- gameplay.observers.BaseStateObserver — DECLARES_METHOD → gameplay.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- gameplay.observers.BaseStateObserver — DECLARES_METHOD → gameplay.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- gameplay.observers.BaseStateObserver — DECLARES_METHOD → gameplay.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- gameplay.observers.BaseStateObserver — DECLARES_METHOD → gameplay.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gameplay.observers.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.observers.BlockingStateClearObserver — DECLARES_METHOD → gameplay.observers.BlockingStateClearObserver.clear (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver — DECLARES_METHOD → gameplay.observers.BlockingStateClearObserver.isObservingState (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver — DECLARES_METHOD → gameplay.observers.BlockingStateClearObserver.onEnterState (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver — DECLARES_METHOD → gameplay.observers.BlockingStateClearObserver.onExitState (Runtime class dictionary)
- gameplay.observers.BlockingStateClearObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gameplay.observers.BlockingStateMixin — DECLARES_METHOD → gameplay.observers.BlockingStateMixin.addEnterBlocker (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin — DECLARES_METHOD → gameplay.observers.BlockingStateMixin.addExitBlocker (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin — DECLARES_METHOD → gameplay.observers.BlockingStateMixin.clearBlockers (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin — DECLARES_METHOD → gameplay.observers.BlockingStateMixin.enterBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin — DECLARES_METHOD → gameplay.observers.BlockingStateMixin.exitBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin — DECLARES_METHOD → gameplay.observers.BlockingStateMixin.waitEnterBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin — DECLARES_METHOD → gameplay.observers.BlockingStateMixin.waitExitBlockersSatisfied (Runtime class dictionary)
- gameplay.observers.BlockingStateMixin — DECLARES_PROPERTY → gameplay.observers.BlockingStateMixin.blockerClearLifetimeStateID (Runtime property descriptor)
- gameplay.observers.BlockingStateMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.observers.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:48Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
