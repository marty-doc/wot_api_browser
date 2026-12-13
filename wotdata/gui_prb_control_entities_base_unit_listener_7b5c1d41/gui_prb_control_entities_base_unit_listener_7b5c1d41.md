# gui.prb_control.entities.base.unit.listener runtime API

- Module: gui.prb_control.entities.base.unit.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:49Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.unit.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IPrbListener", 
    "IStrongholdListener", 
    "IUnitIntroListener", 
    "IUnitListener"
  ]
}

### gui.prb_control.entities.base.unit.listener.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.listener.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

### gui.prb_control.entities.base.unit.listener.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

### gui.prb_control.entities.base.unit.listener.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

### gui.prb_control.entities.base.unit.listener.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IPrbListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "onCommanderIsReady", 
    "onEventFrozenVehiclesChanged", 
    "onPlayersMatching", 
    "onSlotVehileFiltersChanged", 
    "onStrongholdDataChanged", 
    "onStrongholdDoBattleQueue", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onUpdateHeader", 
    "onUpdateReserve", 
    "onUpdateState", 
    "onUpdateTimer"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onCommanderIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onEventFrozenVehiclesChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onPlayersMatching

- Kind: method
- Signature: (self, isPlayersMatchingInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onSlotVehileFiltersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDataChanged

- Kind: method
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDoBattleQueue

- Kind: method
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdMaintenance

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdOnReadyStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateHeader

- Kind: method
- Signature: (self, header, isFirstBattle, isUnitFreezed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateReserve

- Kind: method
- Signature: (self, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateTimer

- Kind: method
- Signature: (self, timer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitAutoSearchSuccess", 
    "onUnitBrowserErrorReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchSuccess

- Kind: method
- Signature: (self, acceptDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitBrowserErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

### gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.listener.IUnitListener"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.unit.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.unit.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.unit.listener.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onCommanderIsReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDataChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdMaintenance (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateHeader (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateReserve (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IStrongholdListener.onUpdateTimer (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IStrongholdListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitAutoSearchSuccess (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitIntroListener.onUnitBrowserErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitIntroListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.base.unit.listener.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.listener.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:49Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
