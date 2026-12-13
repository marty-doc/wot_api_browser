# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:38Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FLRentedCriteriaGroup", 
    "FL_RENT", 
    "PredicateCondition", 
    "RequestCriteria", 
    "RoleCriteriesGroup", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FL_RENT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_setRolesCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.BasicCriteriesGroup"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup._setRolesCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.isApplicableFor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup — INHERITS → gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.lookInInventory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.lookInInventory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.conditions (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup._setRolesCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup.update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup — INHERITS → gui.filters.carousel_filter.BasicCriteriesGroup (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:53Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
