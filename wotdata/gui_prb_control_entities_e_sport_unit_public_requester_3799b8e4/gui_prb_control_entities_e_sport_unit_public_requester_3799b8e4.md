# gui.prb_control.entities.e_sport.unit.public.requester runtime API

- Module: gui.prb_control.entities.e_sport.unit.public.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:16Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.e_sport.unit.public.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IItemsCache", 
    "IPrbListRequester", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "PrbCooldownManager", 
    "REQUEST_TYPE", 
    "UnitsListIterator", 
    "UnitsListRequester", 
    "UnitsUpdateIterator", 
    "Waiting", 
    "dependency", 
    "prb_getters"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/requester.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.LOG_DEBUG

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

### gui.prb_control.entities.e_sport.unit.public.requester.LOG_ERROR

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

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/cooldown.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/cooldown.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListIterator

- Kind: function
- Signature: (requester, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "requester", 
      "data"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_seqs.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_UnitsListRequester__navLeft", 
    "_UnitsListRequester__navRight", 
    "_UnitsListRequester__recenter", 
    "_UnitsListRequester__refresh", 
    "_UnitsListRequester__unitBrowser_onUnitsListReceived", 
    "_UnitsListRequester__unitBrowser_onUnitsListUpdated", 
    "addCacheItem", 
    "getCacheItem", 
    "itemsCache", 
    "removeCacheItem", 
    "request", 
    "setSelectedID", 
    "start", 
    "stop", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navLeft

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navRight

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__recenter

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__refresh

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.addCacheItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.getCacheItem

- Kind: method
- Signature: (self, cfdUnitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cfdUnitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.removeCacheItem

- Kind: method
- Signature: (self, cfdUnitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cfdUnitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.request

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.setSelectedID

- Kind: method
- Signature: (self, selectedID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.subscribe

- Kind: method
- Signature: (self, unitTypeFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitTypeFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsUpdateIterator

- Kind: function
- Signature: (requester, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "requester", 
      "data"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_seqs.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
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

- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.lookupName (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navLeft (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navRight (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__recenter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__refresh (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.addCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.getCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.removeCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.setSelectedID (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.subscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester — INHERITS → gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.cancelCallback (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.close (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaiting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaitingView (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.hide (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isOpened (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isResumeLocked (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isSuspended (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isVisible (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.resume (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.rollback (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.show (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.snapshort (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.requester.Waiting.suspend (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.requester.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.requester — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.public.requester — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:16Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 51 relationships.
