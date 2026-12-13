# battle_royale.gui.royale_models runtime API

- Module: battle_royale.gui.royale_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:55Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### battle_royale.gui.royale_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleRoyaleCycle", 
    "BattleRoyaleSeason", 
    "GameSeason", 
    "absolute_import", 
    "cmp", 
    "namedtuple"
  ]
}

### battle_royale.gui.royale_models.BattleRoyaleCycle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleRoyaleCycle__compare", 
    "getEpicCycleNumber", 
    "getUserName"
  ], 
  "bases": [
    "battle_royale.gui.royale_models.BattleRoyaleCycle"
  ]
}

### battle_royale.gui.royale_models.BattleRoyaleCycle._BattleRoyaleCycle__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.BattleRoyaleCycle"
}

### battle_royale.gui.royale_models.BattleRoyaleCycle.getEpicCycleNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.BattleRoyaleCycle"
}

### battle_royale.gui.royale_models.BattleRoyaleCycle.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.BattleRoyaleCycle"
}

### battle_royale.gui.royale_models.BattleRoyaleSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildCycle"
  ], 
  "bases": [
    "season_common.GameSeason"
  ]
}

### battle_royale.gui.royale_models.BattleRoyaleSeason._buildCycle

- Kind: method
- Signature: (self, idx, status, start, end, number, announceOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.BattleRoyaleSeason"
}

### battle_royale.gui.royale_models.GameSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_buildCycle", 
    "_buildCycles", 
    "getAllCycles", 
    "getCycleEndDate", 
    "getCycleID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getCycleStartDate", 
    "getEndDate", 
    "getFirstCycleInfo", 
    "getLastActiveCycleID", 
    "getLastActiveCycleInfo", 
    "getLastCycleInfo", 
    "getNextByTimeCycle", 
    "getNextCycleInfo", 
    "getNumber", 
    "getPassedCyclesNumber", 
    "getPreannounceStartDate", 
    "getSeasonID", 
    "getStartDate", 
    "getUserName", 
    "hasActiveCycle", 
    "hasTentativeDates", 
    "isLastCycle", 
    "isSingleCycleSeason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.royale_models.GameSeason._buildCycle

- Kind: method
- Signature: (self, idx, status, start, end, number, announceOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason._buildCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getAllCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getCycleEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getCycleOrdinalNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getCycleStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getFirstCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getLastActiveCycleID

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getLastActiveCycleInfo

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getLastCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getNextByTimeCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getNextCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getPassedCyclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getPreannounceStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.hasActiveCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.hasTentativeDates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.isLastCycle

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.GameSeason.isSingleCycleSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.royale_models.GameSeason"
}

### battle_royale.gui.royale_models.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.royale_models.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- battle_royale.gui.royale_models.BattleRoyaleCycle — DECLARES_METHOD → battle_royale.gui.royale_models.BattleRoyaleCycle._BattleRoyaleCycle__compare (Runtime class dictionary)
- battle_royale.gui.royale_models.BattleRoyaleCycle — DECLARES_METHOD → battle_royale.gui.royale_models.BattleRoyaleCycle.getEpicCycleNumber (Runtime class dictionary)
- battle_royale.gui.royale_models.BattleRoyaleCycle — DECLARES_METHOD → battle_royale.gui.royale_models.BattleRoyaleCycle.getUserName (Runtime class dictionary)
- battle_royale.gui.royale_models.BattleRoyaleCycle — INHERITS → battle_royale.gui.royale_models.BattleRoyaleCycle (Runtime class __bases__)
- battle_royale.gui.royale_models.BattleRoyaleSeason — DECLARES_METHOD → battle_royale.gui.royale_models.BattleRoyaleSeason._buildCycle (Runtime class dictionary)
- battle_royale.gui.royale_models.BattleRoyaleSeason — INHERITS → season_common.GameSeason (Runtime class __bases__)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason._buildCycle (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason._buildCycles (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getAllCycles (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getCycleEndDate (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getCycleID (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getCycleInfo (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getCycleStartDate (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getEndDate (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getLastCycleInfo (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getNextCycleInfo (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getNumber (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getSeasonID (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getStartDate (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.getUserName (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.hasActiveCycle (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.hasTentativeDates (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.isLastCycle (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — DECLARES_METHOD → battle_royale.gui.royale_models.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- battle_royale.gui.royale_models.GameSeason — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:10Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 32 relationships.
