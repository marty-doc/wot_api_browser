# gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:53Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FiltrableInventoryCategoryByNationTabView", 
    "GUI_NATIONS", 
    "ItemsWithTypeAndNationFilterTabViewMeta", 
    "R", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "backport", 
    "nations"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getFilteredCriteria", 
    "_initFilter", 
    "_parseLoadedFilters", 
    "_prepareDataForFilterSaving", 
    "_shouldShowCounter", 
    "resetFilter", 
    "selectNation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ItemsWithTypeAndNationFilterTabViewMeta.ItemsWithTypeAndNationFilterTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._getFilteredCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._initFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._parseLoadedFilters

- Kind: method
- Signature: (self, filterDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._prepareDataForFilterSaving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._shouldShowCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.resetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.selectNation

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_initNationFilterS", 
    "selectNation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.as_initNationFilterS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.selectNation

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._parseLoadedFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._prepareDataForFilterSaving (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView._shouldShowCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView.selectNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.FiltrableInventoryCategoryByNationTabView — INHERITS → gui.Scaleform.daapi.view.meta.ItemsWithTypeAndNationFilterTabViewMeta.ItemsWithTypeAndNationFilterTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.as_initNationFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta.selectNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.ItemsWithTypeAndNationFilterTabViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_nation — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:53Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 21 relationships.
