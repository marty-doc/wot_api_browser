# gui.filters.mapbox_carousel_filter runtime API

- Module: gui.filters.mapbox_carousel_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:11Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.filters.mapbox_carousel_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MAPBOX_CAROUSEL_FILTER_CLIENT_1", 
    "MapboxCarouselFilter"
  ]
}

### gui.filters.mapbox_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.mapbox_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.mapbox_carousel_filter.MAPBOX_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.mapbox_carousel_filter.MapboxCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)
- gui.filters.mapbox_carousel_filter.BattlePassCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.filters.mapbox_carousel_filter.MapboxCarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:11Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 4 relationships.
