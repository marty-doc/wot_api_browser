# comp7_ranks_common runtime API

- Module: comp7_ranks_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:46Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### comp7_ranks_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "COMP7_UNDEFINED_DIVISION_ID", 
    "COMP7_UNDEFINED_DIVISION_SERIAL_IDX", 
    "COMP7_UNDEFINED_RANK_ID", 
    "Comp7Division", 
    "Comp7Rank", 
    "Comp7RanksConfig", 
    "Dict", 
    "EXTRA_RANK_TAG", 
    "FrozenSet", 
    "Interval", 
    "Optional", 
    "SoftException", 
    "Tuple", 
    "absolute_import", 
    "cached_property", 
    "cmp", 
    "division", 
    "total_ordering"
  ]
}

### comp7_ranks_common.COMP7_UNDEFINED_DIVISION_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_ranks_common.COMP7_UNDEFINED_DIVISION_SERIAL_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_ranks_common.COMP7_UNDEFINED_RANK_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_ranks_common.Comp7Division

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7Division__compare", 
    "activityPointsPerBattle", 
    "dvsnID", 
    "hasRankInactivity", 
    "index", 
    "range", 
    "rank", 
    "ratingPointsPenalty", 
    "seasonPoints", 
    "serialIdx", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_ranks_common.Comp7Division._Comp7Division__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_ranks_common.Comp7Division"
}

### comp7_ranks_common.Comp7Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "id", 
    "index", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_ranks_common.Comp7Rank.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_ranks_common.Comp7Rank"
}

### comp7_ranks_common.Comp7RanksConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "businessDayStartHour", 
    "divisions", 
    "eliteDivision", 
    "getActivityPointsForBattle", 
    "getDivisionByRating", 
    "getStartRatingForDivision", 
    "ranks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_ranks_common.Comp7RanksConfig.getActivityPointsForBattle

- Kind: method
- Signature: (self, rank, divisionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_ranks_common.Comp7RanksConfig"
}

### comp7_ranks_common.Comp7RanksConfig.getDivisionByRating

- Kind: method
- Signature: (self, points, hasEliteEntitlement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_ranks_common.Comp7RanksConfig"
}

### comp7_ranks_common.Comp7RanksConfig.getStartRatingForDivision

- Kind: method
- Signature: (self, divisionSerialIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_ranks_common.Comp7RanksConfig"
}

### comp7_ranks_common.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### comp7_ranks_common.EXTRA_RANK_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_ranks_common.FrozenSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### comp7_ranks_common.Interval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "EMPTY", 
    "_Interval__compare"
  ], 
  "bases": [
    "intervals.Interval"
  ]
}

### comp7_ranks_common.Interval._Interval__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_ranks_common.Interval"
}

### comp7_ranks_common.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### comp7_ranks_common.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_ranks_common.cached_property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_ranks_common.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### comp7_ranks_common.total_ordering

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_ranks_common.Comp7Division — DECLARES_METHOD → comp7_ranks_common.Comp7Division._Comp7Division__compare (Runtime class dictionary)
- comp7_ranks_common.Comp7Division — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_ranks_common.Comp7RanksConfig — DECLARES_METHOD → comp7_ranks_common.Comp7RanksConfig.getActivityPointsForBattle (Runtime class dictionary)
- comp7_ranks_common.Comp7RanksConfig — DECLARES_METHOD → comp7_ranks_common.Comp7RanksConfig.getDivisionByRating (Runtime class dictionary)
- comp7_ranks_common.Comp7RanksConfig — DECLARES_METHOD → comp7_ranks_common.Comp7RanksConfig.getStartRatingForDivision (Runtime class dictionary)
- comp7_ranks_common.Comp7RanksConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_ranks_common.Comp7Rank — DECLARES_PROPERTY → comp7_ranks_common.Comp7Rank.index (Runtime property descriptor)
- comp7_ranks_common.Comp7Rank — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_ranks_common.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- comp7_ranks_common.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- comp7_ranks_common.FrozenSet — INHERITS → __builtin__.frozenset (Runtime class __bases__)
- comp7_ranks_common.FrozenSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- comp7_ranks_common.Interval — DECLARES_METHOD → comp7_ranks_common.Interval._Interval__compare (Runtime class dictionary)
- comp7_ranks_common.Interval — INHERITS → intervals.Interval (Runtime class __bases__)
- comp7_ranks_common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- comp7_ranks_common.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_ranks_common.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:53Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 17 relationships.
