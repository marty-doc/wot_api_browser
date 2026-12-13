# GlobalMapBase runtime API

- Module: GlobalMapBase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:49Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### GlobalMapBase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "GM_CLIENT_METHOD", 
    "GM_ERROR", 
    "GM_ERROR_NAMES", 
    "GM_OP", 
    "GlobalMapBase", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG_DEV", 
    "OK", 
    "OpsUnpacker", 
    "absolute_import", 
    "initOpsFormatDef", 
    "packPascalString", 
    "pickle", 
    "struct", 
    "unpackPascalString", 
    "viewitems", 
    "xrange"
  ]
}

### GlobalMapBase.GM_CLIENT_METHOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "JOIN_BATTLE", 
    "KEEP_ALIVE", 
    "SET_DEV_MODE", 
    "SUBSCRIBE", 
    "UNSUBSCRIBE"
  ], 
  "bases": []
}

### GlobalMapBase.GM_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BAD_METHOD", 
    "BATTLE_NOT_FOUND", 
    "METHOD_COOLDOWN", 
    "NO_CLAN", 
    "OK", 
    "UNIT_NOT_READY", 
    "WAIT_OK"
  ], 
  "bases": []
}

### GlobalMapBase.GM_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISH_BATTLE", 
    "ON_CLAN_RESTORED", 
    "REMOVE_BATTLE", 
    "REMOVE_BATTLE_UNIT", 
    "UNPACK_BATTLE", 
    "UNPACK_BATTLE_UNIT"
  ], 
  "bases": []
}

### GlobalMapBase.GlobalMapBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "FORMAT_ADD_BATTLE_HEADER", 
    "FORMAT_ADD_BATTLE_UNIT_HEADER", 
    "FORMAT_HEADER", 
    "SIZE_ADD_BATTLE_HEADER", 
    "SIZE_ADD_BATTLE_UNIT_HEADER", 
    "SIZE_HEADER", 
    "_addBattle", 
    "_addBattleUnit", 
    "_empty", 
    "_finishBattle", 
    "_opsFormatDefs", 
    "_persist", 
    "_removeBattle", 
    "_removeBattleUnit", 
    "_unpackBattle", 
    "_unpackBattleUnit", 
    "deserialize", 
    "pack", 
    "serialize", 
    "unpack"
  ], 
  "bases": [
    "ops_pack.OpsUnpacker"
  ]
}

### GlobalMapBase.GlobalMapBase._addBattle

- Kind: method
- Signature: (self, battleID, peripheryID, createTime, startTime, localizedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._addBattleUnit

- Kind: method
- Signature: (self, battleID, strUnitUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._empty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._finishBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._persist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._removeBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._removeBattleUnit

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._unpackBattle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase._unpackBattleUnit

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase.deserialize

- Kind: method
- Signature: (self, pdata)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase.serialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.GlobalMapBase.unpack

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.GlobalMapBase"
}

### GlobalMapBase.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GlobalMapBase.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GlobalMapBase.OK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### GlobalMapBase.OpsUnpacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_appendOp", 
    "_onUnpackedOp", 
    "storeOp", 
    "unpackOps"
  ], 
  "bases": []
}

### GlobalMapBase.OpsUnpacker._appendOp

- Kind: method
- Signature: (self, op, packedArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

### GlobalMapBase.OpsUnpacker._onUnpackedOp

- Kind: method
- Signature: (self, opCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

### GlobalMapBase.OpsUnpacker.storeOp

- Kind: method
- Signature: (self, op, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

### GlobalMapBase.OpsUnpacker.unpackOps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GlobalMapBase.OpsUnpacker"
}

### GlobalMapBase.initOpsFormatDef

- Kind: function
- Signature: (opsFormatDefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GlobalMapBase.packPascalString

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GlobalMapBase.unpackPascalString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GlobalMapBase.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GlobalMapBase.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._addBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._addBattleUnit (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._empty (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._finishBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._persist (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._removeBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._removeBattleUnit (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._unpackBattle (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase._unpackBattleUnit (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase.deserialize (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase.pack (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase.serialize (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — DECLARES_METHOD → GlobalMapBase.GlobalMapBase.unpack (Runtime class dictionary)
- GlobalMapBase.GlobalMapBase — INHERITS → ops_pack.OpsUnpacker (Runtime class __bases__)
- GlobalMapBase.OpsUnpacker — DECLARES_METHOD → GlobalMapBase.OpsUnpacker._appendOp (Runtime class dictionary)
- GlobalMapBase.OpsUnpacker — DECLARES_METHOD → GlobalMapBase.OpsUnpacker._onUnpackedOp (Runtime class dictionary)
- GlobalMapBase.OpsUnpacker — DECLARES_METHOD → GlobalMapBase.OpsUnpacker.storeOp (Runtime class dictionary)
- GlobalMapBase.OpsUnpacker — DECLARES_METHOD → GlobalMapBase.OpsUnpacker.unpackOps (Runtime class dictionary)
- GlobalMapBase.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- GlobalMapBase — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- GlobalMapBase — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:49Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 21 relationships.
