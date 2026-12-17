# ClientGlobalMap runtime API

- Module: ClientGlobalMap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:45Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### ClientGlobalMap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 15, 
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
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap._ClientGlobalMap__getNextRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap._removeBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap._removeBattleUnit

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap._unpackBattle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap._unpackBattleUnit

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.joinBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.keepAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.onGlobalMapReply

- Kind: method
- Signature: (self, reqID, resultCode, resultString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reqID", 
      "resultCode", 
      "resultString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.onGlobalMapUpdate

- Kind: method
- Signature: (self, packedOps, packedUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "packedOps", 
      "packedUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.setAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.setDevMode

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.ClientGlobalMap.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GM_CLIENT_METHOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 20, 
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
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "battleID", 
      "peripheryID", 
      "createTime", 
      "startTime", 
      "localizedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._addBattleUnit

- Kind: method
- Signature: (self, battleID, strUnitUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleID", 
      "strUnitUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._empty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._finishBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._persist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._removeBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._removeBattleUnit

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._unpackBattle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase._unpackBattleUnit

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase.deserialize

- Kind: method
- Signature: (self, pdata)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pdata"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isForced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase.serialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.GlobalMapBase.unpack

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientGlobalMap.GlobalMapBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/GlobalMapBase.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientGlobalMap.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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

- 2026-12-17T11:52:45Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
