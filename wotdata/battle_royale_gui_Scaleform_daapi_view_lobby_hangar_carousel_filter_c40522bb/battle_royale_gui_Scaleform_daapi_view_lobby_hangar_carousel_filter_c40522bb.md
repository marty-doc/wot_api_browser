# battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:18Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "ROYALE_CAROUSEL_FILTER_CLIENT_1", 
    "RoyaleCarouselFilter", 
    "absolute_import", 
    "carousel_filter"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.ROYALE_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.ROYALE_CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.ROYALE_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getFromServerStorage", 
    "_setCriteriaGroups"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter._getFromServerStorage

- Kind: method
- Signature: (self, defaultFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultFilters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/filter.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/filter.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter._getFromServerStorage (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter._setCriteriaGroups (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter.RoyaleCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.filter — IMPORTS → gui.filters.carousel_filter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:18Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 4 relationships.
