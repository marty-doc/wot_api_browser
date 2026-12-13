# gui.prb_control.entities.e_sport.unit.public.requester runtime API

- Module: gui.prb_control.entities.e_sport.unit.public.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:51Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.e_sport.unit.public.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "attribute_count": 12, 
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
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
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
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
}

### gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IItemsCache"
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
  "attribute_count": 7, 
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
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.IPrbListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.e_sport.unit.public.requester.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager"
}

### gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.PrbCooldownManager"
}

### gui.prb_control.entities.e_sport.unit.public.requester.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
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
  "callable": true
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__navRight

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__recenter

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__refresh

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.addCacheItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.getCacheItem

- Kind: method
- Signature: (self, cfdUnitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.removeCacheItem

- Kind: method
- Signature: (self, cfdUnitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.request

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.setSelectedID

- Kind: method
- Signature: (self, selectedID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.subscribe

- Kind: method
- Signature: (self, unitTypeFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.UnitsListRequester"
}

### gui.prb_control.entities.e_sport.unit.public.requester.UnitsUpdateIterator

- Kind: function
- Signature: (requester, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
}

### gui.prb_control.entities.e_sport.unit.public.requester.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.requester.Waiting"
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

- 2026-12-13T12:25:51Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 51 relationships.
