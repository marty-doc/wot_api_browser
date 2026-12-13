# battle_results.battle_results_common runtime API

- Module: battle_results.battle_results_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:48Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### battle_results.battle_results_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_PASS_RESULTS", 
    "BATTLE_RESULTS", 
    "BadgesCommon", 
    "DeltaPacker", 
    "DictPacker", 
    "ENTRY_TYPE", 
    "FLAG_ACTION", 
    "MergeDictPacker", 
    "SimpleDictPacker", 
    "VEHICLE_DEVICE_TYPE_NAMES", 
    "VEHICLE_TANKMAN_TYPE_NAMES", 
    "ValueReplayPacker", 
    "absolute_import", 
    "roundToInt"
  ]
}

### battle_results.battle_results_common.BadgesCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BADGES_EXTRA_INFO", 
    "_BADGE_IDS", 
    "_BADGE_IDS_LEN_FORMAT", 
    "_getBadgeIDsFormat", 
    "_packLen", 
    "_unpackLen", 
    "getExtraInfo", 
    "packPlayerBadges", 
    "selectedBadgesEmpty", 
    "unpackPlayerBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results.battle_results_common.BadgesCommon._getBadgeIDsFormat

- Kind: method
- Signature: (badgesLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

### battle_results.battle_results_common.BadgesCommon._packLen

- Kind: method
- Signature: (lenValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

### battle_results.battle_results_common.BadgesCommon._unpackLen

- Kind: method
- Signature: (packedData, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

### battle_results.battle_results_common.BadgesCommon.getExtraInfo

- Kind: method
- Signature: (account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

### battle_results.battle_results_common.BadgesCommon.packPlayerBadges

- Kind: method
- Signature: (badgesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

### battle_results.battle_results_common.BadgesCommon.selectedBadgesEmpty

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

### battle_results.battle_results_common.BadgesCommon.unpackPlayerBadges

- Kind: method
- Signature: (packedData, initialOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

### battle_results.battle_results_common.DeltaPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results.battle_results_common.DeltaPacker.pack

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.DeltaPacker"
}

### battle_results.battle_results_common.DeltaPacker.unpack

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.DeltaPacker"
}

### battle_results.battle_results_common.DictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "checksum", 
    "getChecksum", 
    "getDefaultValue", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results.battle_results_common.DictPacker.checksum

- Kind: method
- Signature: (metaData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

### battle_results.battle_results_common.DictPacker.getChecksum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

### battle_results.battle_results_common.DictPacker.getDefaultValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

### battle_results.battle_results_common.DictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

### battle_results.battle_results_common.DictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

### battle_results.battle_results_common.ENTRY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

### battle_results.battle_results_common.FLAG_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAPTURED", 
    "LOST", 
    "PICKED_UP_FROM_BASE", 
    "PICKED_UP_FROM_GROUND", 
    "RANGE"
  ], 
  "bases": []
}

### battle_results.battle_results_common.MergeDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results.battle_results_common.MergeDictPacker.merge

- Kind: method
- Signature: (self, pack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

### battle_results.battle_results_common.MergeDictPacker.meta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

### battle_results.battle_results_common.MergeDictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

### battle_results.battle_results_common.MergeDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

### battle_results.battle_results_common.SimpleDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results.battle_results_common.SimpleDictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.SimpleDictPacker"
}

### battle_results.battle_results_common.SimpleDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.SimpleDictPacker"
}

### battle_results.battle_results_common.ValueReplayPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": []
}

### battle_results.battle_results_common.ValueReplayPacker.pack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.ValueReplayPacker"
}

### battle_results.battle_results_common.ValueReplayPacker.unpack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_results_common.ValueReplayPacker"
}

### battle_results.battle_results_common.roundToInt

- Kind: function
- Signature: (val)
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

- battle_results.battle_results_common.BadgesCommon — DECLARES_METHOD → battle_results.battle_results_common.BadgesCommon._getBadgeIDsFormat (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon — DECLARES_METHOD → battle_results.battle_results_common.BadgesCommon._packLen (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon — DECLARES_METHOD → battle_results.battle_results_common.BadgesCommon._unpackLen (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon — DECLARES_METHOD → battle_results.battle_results_common.BadgesCommon.getExtraInfo (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon — DECLARES_METHOD → battle_results.battle_results_common.BadgesCommon.packPlayerBadges (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon — DECLARES_METHOD → battle_results.battle_results_common.BadgesCommon.selectedBadgesEmpty (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon — DECLARES_METHOD → battle_results.battle_results_common.BadgesCommon.unpackPlayerBadges (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.DeltaPacker — DECLARES_METHOD → battle_results.battle_results_common.DeltaPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.DeltaPacker — DECLARES_METHOD → battle_results.battle_results_common.DeltaPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.DeltaPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.DictPacker — DECLARES_METHOD → battle_results.battle_results_common.DictPacker.checksum (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker — DECLARES_METHOD → battle_results.battle_results_common.DictPacker.getChecksum (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker — DECLARES_METHOD → battle_results.battle_results_common.DictPacker.getDefaultValue (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker — DECLARES_METHOD → battle_results.battle_results_common.DictPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker — DECLARES_METHOD → battle_results.battle_results_common.DictPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.MergeDictPacker — DECLARES_METHOD → battle_results.battle_results_common.MergeDictPacker.merge (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker — DECLARES_METHOD → battle_results.battle_results_common.MergeDictPacker.meta (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker — DECLARES_METHOD → battle_results.battle_results_common.MergeDictPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker — DECLARES_METHOD → battle_results.battle_results_common.MergeDictPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.SimpleDictPacker — DECLARES_METHOD → battle_results.battle_results_common.SimpleDictPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.SimpleDictPacker — DECLARES_METHOD → battle_results.battle_results_common.SimpleDictPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.SimpleDictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.ValueReplayPacker — DECLARES_METHOD → battle_results.battle_results_common.ValueReplayPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.ValueReplayPacker — DECLARES_METHOD → battle_results.battle_results_common.ValueReplayPacker.unpack (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:48Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 27 relationships.
