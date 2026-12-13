# gui.impl.lobby.crew.crew_helpers.sort_helpers runtime API

- Module: gui.impl.lobby.crew.crew_helpers.sort_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:23Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.sort_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "KeySortRequestCriteria", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "SortHeap", 
    "SortRequestCriteria", 
    "heapq", 
    "math"
  ]
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.KeySortRequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "getSortedList", 
    "pop", 
    "push", 
    "rebuild", 
    "remove", 
    "updateRoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.getSortedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.push

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.rebuild

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.updateRoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap"
}

### gui.impl.lobby.crew.crew_helpers.sort_helpers.SortRequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_CONDITIONS_NUM", 
    "MAX_MASK"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.crew_helpers.sort_helpers.KeySortRequestCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.getSortedList (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.pop (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.push (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.rebuild (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.remove (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortHeap — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.sort_helpers.SortRequestCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.sort_helpers — IMPORTS → heapq (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.sort_helpers — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:23Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
