# gui.impl.lobby.mode_selector.items.trainings_mode_selector_item runtime API

- Module: gui.impl.lobby.mode_selector.items.trainings_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:23Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ModeSelectorLegacyItem", 
    "R", 
    "TrainingListRequester", 
    "TrainingsModeSelectorItem", 
    "backport"
  ]
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "UPDATE_LIST_TIMEOUT", 
    "_TrainingListRequester__pe_onPrebattlesListReceived", 
    "_TrainingListRequester__request", 
    "_TrainingListRequester__setTimeout", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived

- Kind: method
- Signature: (self, prbType, count, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__setTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TrainingsModeSelectorItem__requester", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing", 
    "_onListReceived"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__request (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester._TrainingListRequester__setTimeout (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.request (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.start (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester.stop (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingListRequester — INHERITS → gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem._onListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item.TrainingsModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.trainings_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:33Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
