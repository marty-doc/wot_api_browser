# gui.battle_control.battle_cache.cache_records runtime API

- Module: gui.battle_control.battle_cache.cache_records
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:54Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.battle_control.battle_cache.cache_records

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AbstractCacheRecord", 
    "BRInitialModules", 
    "CACHE_RECORDS_IDS", 
    "CONST_CONTAINER", 
    "IBattleSessionProvider", 
    "LOG_ERROR", 
    "RelationsCacheRecord", 
    "TmpBRProgressionCacheRecord", 
    "_IGNORE_LIST_FORMAT", 
    "_IGNORE_LIST_RECORD_FORMAT", 
    "_IGNORE_LIST_SIZE_FORMAT", 
    "_IGNORE_LIST_SIZE_LEN", 
    "_MODULE_LIST_FORMAT", 
    "_MODULE_LIST_RECORD_FORMAT", 
    "_MODULE_LIST_SIZE_FORMAT", 
    "_MODULE_LIST_SIZE_LEN", 
    "_RELATIONS_KEYS_LIST_FORMAT", 
    "_RELATIONS_SIZE_FORMAT", 
    "_RELATIONS_SIZE_LEN", 
    "_RELATIONS_VALUES_LIST_FORMAT", 
    "_Relations", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "listvalues", 
    "struct", 
    "weakref", 
    "zip"
  ]
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "get", 
    "getRecordID", 
    "load", 
    "pack", 
    "save", 
    "sessionProvider", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.get

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.getRecordID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.unpack

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.BRInitialModules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRecordID"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord"
  ]
}

### gui.battle_control.battle_cache.cache_records.BRInitialModules.getRecordID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.BRInitialModules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.CACHE_RECORDS_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INITIAL_MODULES", 
    "RELATIONS", 
    "TMP_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider"
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RelationsCacheRecord__addRelation", 
    "_RelationsCacheRecord__checkRelation", 
    "_RelationsCacheRecord__removeRelation", 
    "addFriend", 
    "addIgnored", 
    "addTmpIgnored", 
    "clear", 
    "getRecordID", 
    "isFriend", 
    "isIgnored", 
    "isTmpIgnored", 
    "pack", 
    "removeFriend", 
    "removeIgnored", 
    "removeTmpIgnored", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__addRelation

- Kind: method
- Signature: (self, vehicleID, relationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "relationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__checkRelation

- Kind: method
- Signature: (self, vehicleID, relationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "relationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__removeRelation

- Kind: method
- Signature: (self, vehicleID, relationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "relationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addFriend

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addTmpIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.getRecordID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isFriend

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isTmpIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeFriend

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeTmpIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.unpack

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addModule", 
    "getModules", 
    "getRecordID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.addModule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getRecordID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.unpack

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_RECORD_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_SIZE_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._IGNORE_LIST_SIZE_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_RECORD_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_SIZE_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._MODULE_LIST_SIZE_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_cache.cache_records._RELATIONS_KEYS_LIST_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._RELATIONS_SIZE_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._RELATIONS_SIZE_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_cache.cache_records._RELATIONS_VALUES_LIST_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache.cache_records._Relations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FRIEND", 
    "IGNORED", 
    "TMP_IGNORED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.battle_cache.cache_records.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_control.battle_cache.cache_records.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.cache_records.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.get (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.load (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.save (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.AbstractCacheRecord — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.BRInitialModules — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.BRInitialModules.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.BRInitialModules — INHERITS → gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.CACHE_RECORDS_IDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.battle_cache.cache_records.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.battle_cache.cache_records.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__addRelation (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__checkRelation (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord._RelationsCacheRecord__removeRelation (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addFriend (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isFriend (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.isTmpIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeFriend (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.RelationsCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.RelationsCacheRecord — INHERITS → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.addModule (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getModules (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord — DECLARES_METHOD → gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.battle_cache.cache_records.TmpBRProgressionCacheRecord — INHERITS → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records._Relations — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.cache_records — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.battle_cache.cache_records — IMPORTS → struct (Runtime module namespace reference)
- gui.battle_control.battle_cache.cache_records — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:54Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 83 relationships.
