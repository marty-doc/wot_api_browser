# gui.prb_control.factories.ControlFactory runtime API

- Module: gui.prb_control.factories.ControlFactory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:02Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.prb_control.factories.ControlFactory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ControlFactory", 
    "FUNCTIONAL_FLAG", 
    "LOG_DEBUG", 
    "PlayerDecorator"
  ]
}

### gui.prb_control.factories.ControlFactory.ControlFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_createEntityByType", 
    "_createEntryByAction", 
    "_createEntryByType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.ControlFactory.ControlFactory._createEntityByType

- Kind: method
- Signature: (cls, entityType, available, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByAction

- Kind: method
- Signature: (cls, action, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByType

- Kind: method
- Signature: (cls, entryType, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory.createPlayerInfo

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.ControlFactory.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactory.ControlFactory"
}

### gui.prb_control.factories.ControlFactory.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.factories.ControlFactory.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.ControlFactory.PlayerDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.ControlFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.ControlFactory.ControlFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.ControlFactory.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.ControlFactory.PlayerDecorator — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:02Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 12 relationships.
