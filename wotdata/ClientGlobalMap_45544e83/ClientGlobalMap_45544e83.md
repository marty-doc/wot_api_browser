# ClientGlobalMap runtime API

- Module: ClientGlobalMap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:23Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### ClientGlobalMap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ClientGlobalMap", 
    "Event", 
    "GM_CLIENT_METHOD", 
    "GlobalMapBase", 
    "LOG_DEBUG_DEV", 
    "absolute_import"
  ]
}

### ClientGlobalMap.ClientGlobalMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ClientGlobalMap__callGlobalMapMethod", 
    "_ClientGlobalMap__getNextRequestID", 
    "_removeBattle", 
    "_removeBattleUnit", 
    "_unpackBattle", 
    "_unpackBattleUnit", 
    "clear", 
    "joinBattle", 
    "keepAlive", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "setAccount", 
    "setDevMode", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "GlobalMapBase.GlobalMapBase"
  ]
}

### ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__callGlobalMapMethod

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__getNextRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap._removeBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap._removeBattleUnit

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap._unpackBattle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap._unpackBattleUnit

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.joinBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.keepAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.onGlobalMapReply

- Kind: method
- Signature: (self, reqID, resultCode, resultString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.onGlobalMapUpdate

- Kind: method
- Signature: (self, packedOps, packedUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.setAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.setDevMode

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.ClientGlobalMap.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap"
}

### ClientGlobalMap.GM_CLIENT_METHOD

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

### ClientGlobalMap.GlobalMapBase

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

### ClientGlobalMap.GlobalMapBase._addBattle

- Kind: method
- Signature: (self, battleID, peripheryID, createTime, startTime, localizedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._addBattleUnit

- Kind: method
- Signature: (self, battleID, strUnitUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._empty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._finishBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._persist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._removeBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._removeBattleUnit

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._unpackBattle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase._unpackBattleUnit

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase.deserialize

- Kind: method
- Signature: (self, pdata)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase.serialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.GlobalMapBase.unpack

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase"
}

### ClientGlobalMap.LOG_DEBUG_DEV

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

- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__callGlobalMapMethod (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__getNextRequestID (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap._removeBattle (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap._removeBattleUnit (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap._unpackBattle (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap._unpackBattleUnit (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.clear (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.joinBattle (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.keepAlive (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.onGlobalMapReply (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.onGlobalMapUpdate (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.setAccount (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.setDevMode (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.subscribe (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — DECLARES_METHOD → ClientGlobalMap.ClientGlobalMap.unsubscribe (Runtime class dictionary)
- ClientGlobalMap.ClientGlobalMap — INHERITS → GlobalMapBase.GlobalMapBase (Runtime class __bases__)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._addBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._addBattleUnit (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._empty (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._finishBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._persist (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._removeBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._removeBattleUnit (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._unpackBattle (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase._unpackBattleUnit (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase.deserialize (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase.pack (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase.serialize (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — DECLARES_METHOD → ClientGlobalMap.GlobalMapBase.unpack (Runtime class dictionary)
- ClientGlobalMap.GlobalMapBase — INHERITS → ops_pack.OpsUnpacker (Runtime class __bases__)
- ClientGlobalMap — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:34Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
