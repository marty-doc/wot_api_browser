# gui.prb_control.entities.listener runtime API

- Module: gui.prb_control.entities.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:53Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IGlobalListener", 
    "ILegacyListener", 
    "IPrbListener", 
    "IPreQueueListener", 
    "IStrongholdListener", 
    "IUnitListener"
  ]
}

### gui.prb_control.entities.listener.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

### gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

### gui.prb_control.entities.listener.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

### gui.prb_control.entities.listener.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener"
}

### gui.prb_control.entities.listener.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener"
}

### gui.prb_control.entities.listener.IPrbListener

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

### gui.prb_control.entities.listener.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

### gui.prb_control.entities.listener.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

### gui.prb_control.entities.listener.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

### gui.prb_control.entities.listener.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

### gui.prb_control.entities.listener.IPreQueueListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPreQueueSettingsChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.listener.IPreQueueListener.onArenaJoinFailure

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

### gui.prb_control.entities.listener.IPreQueueListener.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

### gui.prb_control.entities.listener.IPreQueueListener.onEnqueueError

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

### gui.prb_control.entities.listener.IPreQueueListener.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

### gui.prb_control.entities.listener.IPreQueueListener.onKickedFromArena

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

### gui.prb_control.entities.listener.IPreQueueListener.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

### gui.prb_control.entities.listener.IPreQueueListener.onPreQueueSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener"
}

### gui.prb_control.entities.listener.IStrongholdListener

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

### gui.prb_control.entities.listener.IStrongholdListener.onCommanderIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onEventFrozenVehiclesChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onPlayersMatching

- Kind: method
- Signature: (self, isPlayersMatchingInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onSlotVehileFiltersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDataChanged

- Kind: method
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDoBattleQueue

- Kind: method
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdMaintenance

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdOnReadyStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateHeader

- Kind: method
- Signature: (self, header, isFirstBattle, isUnitFreezed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateReserve

- Kind: method
- Signature: (self, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateTimer

- Kind: method
- Signature: (self, timer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener"
}

### gui.prb_control.entities.listener.IUnitListener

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

### gui.prb_control.entities.listener.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

### gui.prb_control.entities.listener.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.listener.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onCommanderIsReady (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDataChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdMaintenance (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateHeader (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateReserve (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateState (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateTimer (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:53Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 69 relationships.
