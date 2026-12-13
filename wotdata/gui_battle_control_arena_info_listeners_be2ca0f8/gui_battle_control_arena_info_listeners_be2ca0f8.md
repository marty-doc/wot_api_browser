# gui.battle_control.arena_info.listeners runtime API

- Module: gui.battle_control.arena_info.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:58Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ArenaPeriodListener", 
    "ArenaSpaceLoadListener", 
    "ArenaTeamBasesListener", 
    "ArenaVehiclesListener", 
    "BigWorld", 
    "ContactsListener", 
    "FINISH_REASON", 
    "INVALIDATE_OP", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "ListenersCollection", 
    "PersonalInvitationsListener", 
    "PositionsListener", 
    "SquadInvitationsFilter", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "ViewPointsListener", 
    "_ADDITIONAL_LOAD_WAIT", 
    "_INFLUX_INVALIDATION_PERIOD", 
    "_LOAD_STATE_FLAG", 
    "_Listener", 
    "_MAX_PROGRESS_VALUE", 
    "_PeriodAdditionalInfo", 
    "_SCOPE", 
    "_SPACE_INVALIDATION_PERIOD", 
    "_TAGS_TO_UPDATE", 
    "_getPeriodAdditionalInfo", 
    "absolute_import", 
    "functools", 
    "g_messengerEvents", 
    "iteritems", 
    "namedtuple", 
    "operator", 
    "prbInvitesProperty", 
    "safeExecute", 
    "weakref"
  ]
}

### gui.battle_control.arena_info.listeners.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.listeners.ArenaPeriodListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ArenaPeriodListener__arena_onPeriodChange", 
    "_ArenaPeriodListener__setPeriodInfo", 
    "addController", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.ArenaPeriodListener._ArenaPeriodListener__arena_onPeriodChange

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaPeriodListener"
}

### gui.battle_control.arena_info.listeners.ArenaPeriodListener._ArenaPeriodListener__setPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaPeriodListener"
}

### gui.battle_control.arena_info.listeners.ArenaPeriodListener.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaPeriodListener"
}

### gui.battle_control.arena_info.listeners.ArenaPeriodListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaPeriodListener"
}

### gui.battle_control.arena_info.listeners.ArenaPeriodListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaPeriodListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ArenaSpaceLoadListener__clearInfluxCallback", 
    "_ArenaSpaceLoadListener__clearSpaceCallback", 
    "_ArenaSpaceLoadListener__loadCompleteDelayed", 
    "_ArenaSpaceLoadListener__loadInfluxCallback", 
    "_ArenaSpaceLoadListener__loadSpaceCallback", 
    "_ArenaSpaceLoadListener__onArenaLoadCompleted", 
    "_ArenaSpaceLoadListener__onSpaceLoadCompleted", 
    "_ArenaSpaceLoadListener__onSpaceLoadStarted", 
    "_ArenaSpaceLoadListener__onSpaceLoadUpdated", 
    "addController", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__clearInfluxCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__clearSpaceCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__loadCompleteDelayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__loadInfluxCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__loadSpaceCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onArenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onSpaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onSpaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onSpaceLoadUpdated

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener"
}

### gui.battle_control.arena_info.listeners.ArenaTeamBasesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ArenaTeamBasesListener__arena_onPeriodChange", 
    "_ArenaTeamBasesListener__arena_onTeamBaseCaptured", 
    "_ArenaTeamBasesListener__arena_onTeamBasePointsUpdate", 
    "_ArenaTeamBasesListener__baseIDs", 
    "_ArenaTeamBasesListener__points", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.ArenaTeamBasesListener._ArenaTeamBasesListener__arena_onPeriodChange

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaTeamBasesListener"
}

### gui.battle_control.arena_info.listeners.ArenaTeamBasesListener._ArenaTeamBasesListener__arena_onTeamBaseCaptured

- Kind: method
- Signature: (self, team, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaTeamBasesListener"
}

### gui.battle_control.arena_info.listeners.ArenaTeamBasesListener._ArenaTeamBasesListener__arena_onTeamBasePointsUpdate

- Kind: method
- Signature: (self, team, baseID, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaTeamBasesListener"
}

### gui.battle_control.arena_info.listeners.ArenaTeamBasesListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaTeamBasesListener"
}

### gui.battle_control.arena_info.listeners.ArenaTeamBasesListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaTeamBasesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ArenaVehiclesListener__arena_onAvatarReady", 
    "_ArenaVehiclesListener__arena_onChatCommandTargetUpdate", 
    "_ArenaVehiclesListener__arena_onChatCommandTriggered", 
    "_ArenaVehiclesListener__arena_onFogOfWarEnabled", 
    "_ArenaVehiclesListener__arena_onFogOfWarHiddenVehiclesSet", 
    "_ArenaVehiclesListener__arena_onGameModeSpecificStats", 
    "_ArenaVehiclesListener__arena_onInteractiveStats", 
    "_ArenaVehiclesListener__arena_onNewStatisticsReceived", 
    "_ArenaVehiclesListener__arena_onNewVehicleListReceived", 
    "_ArenaVehiclesListener__arena_onTeamKiller", 
    "_ArenaVehiclesListener__arena_onUpdatePriorityChatCommand", 
    "_ArenaVehiclesListener__arena_onVehicleAdded", 
    "_ArenaVehiclesListener__arena_onVehicleKilled", 
    "_ArenaVehiclesListener__arena_onVehicleRecovered", 
    "_ArenaVehiclesListener__arena_onVehicleStatisticsUpdate", 
    "_ArenaVehiclesListener__arena_onVehicleUpdated", 
    "_ArenaVehiclesListener__callbackID", 
    "_ArenaVehiclesListener__clearCallback", 
    "_ArenaVehiclesListener__handleCallback", 
    "_ArenaVehiclesListener__isRequiredDataExists", 
    "_ArenaVehiclesListener__setCallback", 
    "addController", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onAvatarReady

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onChatCommandTargetUpdate

- Kind: method
- Signature: (self, isStatic, chatCommandStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onChatCommandTriggered

- Kind: method
- Signature: (self, chatCommands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onFogOfWarEnabled

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onFogOfWarHiddenVehiclesSet

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onGameModeSpecificStats

- Kind: method
- Signature: (self, isStatic, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onInteractiveStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onNewStatisticsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onNewVehicleListReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onTeamKiller

- Kind: method
- Signature: (self, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onUpdatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleAdded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleKilled

- Kind: method
- Signature: (self, victimID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleRecovered

- Kind: method
- Signature: (self, vehID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleStatisticsUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleUpdated

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__clearCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__handleCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__isRequiredDataExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__setCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ArenaVehiclesListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ArenaVehiclesListener"
}

### gui.battle_control.arena_info.listeners.ContactsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ContactsListener__me_onBattleUserActionReceived", 
    "_ContactsListener__me_onUsersListReceived", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.ContactsListener._ContactsListener__me_onBattleUserActionReceived

- Kind: method
- Signature: (self, actionID, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ContactsListener"
}

### gui.battle_control.arena_info.listeners.ContactsListener._ContactsListener__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ContactsListener"
}

### gui.battle_control.arena_info.listeners.ContactsListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ContactsListener"
}

### gui.battle_control.arena_info.listeners.ContactsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ContactsListener"
}

### gui.battle_control.arena_info.listeners.FINISH_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AFK", 
    "ALLY_KILLED", 
    "BASE", 
    "DAMAGE_DEALT", 
    "DESTROYED_OBJECTS", 
    "DRAW_RESOLVED_REASONS", 
    "EXTERMINATION", 
    "FAILURE", 
    "FIRST_KILL", 
    "OBJECTIVES_COMPLETED", 
    "OWN_VEHICLE_DESTROYED", 
    "RIGGED_BATTLE", 
    "SURVIVORS_LEFT", 
    "TECHNICAL", 
    "TIMEOUT", 
    "UNKNOWN", 
    "WIN_POINTS", 
    "WIN_POINTS_CAP"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.listeners.INVALIDATE_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.listeners.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.listeners.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.listeners.ListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ListenersCollection__battleCtx", 
    "_ListenersCollection__contacts", 
    "_ListenersCollection__invitations", 
    "_ListenersCollection__loader", 
    "_ListenersCollection__period", 
    "_ListenersCollection__positions", 
    "_ListenersCollection__teamsBases", 
    "_ListenersCollection__vehicles", 
    "_ListenersCollection__viewPoints", 
    "addController", 
    "clear", 
    "removeController", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.ListenersCollection.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ListenersCollection"
}

### gui.battle_control.arena_info.listeners.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ListenersCollection"
}

### gui.battle_control.arena_info.listeners.ListenersCollection.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ListenersCollection"
}

### gui.battle_control.arena_info.listeners.ListenersCollection.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ListenersCollection"
}

### gui.battle_control.arena_info.listeners.ListenersCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ListenersCollection"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PersonalInvitationsListener__filter", 
    "_PersonalInvitationsListener__im_onInvitesListInited", 
    "_PersonalInvitationsListener__im_onReceivedInviteModified", 
    "_PersonalInvitationsListener__im_onSentInviteListModified", 
    "_PersonalInvitationsListener__updateFilteredStatuses", 
    "_PersonalInvitationsListener__updateInvitationsStatuses", 
    "addController", 
    "prbInvites", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__im_onInvitesListInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__im_onReceivedInviteModified

- Kind: method
- Signature: (self, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__im_onSentInviteListModified

- Kind: method
- Signature: (self, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__updateFilteredStatuses

- Kind: method
- Signature: (self, filtered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__updateInvitationsStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PersonalInvitationsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PersonalInvitationsListener"
}

### gui.battle_control.arena_info.listeners.PositionsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PositionsListener__arena_onPositionsUpdated", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.PositionsListener._PositionsListener__arena_onPositionsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PositionsListener"
}

### gui.battle_control.arena_info.listeners.PositionsListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PositionsListener"
}

### gui.battle_control.arena_info.listeners.PositionsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.PositionsListener"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_SquadInvitationsFilter__arenaUniqueID", 
    "_SquadInvitationsFilter__isInviteValid", 
    "_SquadInvitationsFilter__isReceivingProhibited", 
    "_SquadInvitationsFilter__isSendingProhibited", 
    "_SquadInvitationsFilter__received", 
    "_SquadInvitationsFilter__sent", 
    "addReceivedInvite", 
    "addSentInvite", 
    "filterReceivedInvites", 
    "filterSentInvites", 
    "isReceivingProhibited", 
    "isSendingProhibited", 
    "setArenaUniqueID", 
    "updatePersonalInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter._SquadInvitationsFilter__isInviteValid

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.addReceivedInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.addSentInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.filterReceivedInvites

- Kind: method
- Signature: (self, getter, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.filterSentInvites

- Kind: method
- Signature: (self, getter, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.isReceivingProhibited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.isSendingProhibited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.setArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.SquadInvitationsFilter.updatePersonalInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.SquadInvitationsFilter"
}

### gui.battle_control.arena_info.listeners.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.listeners.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.listeners.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.USER_TAG"
}

### gui.battle_control.arena_info.listeners.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.USER_TAG"
}

### gui.battle_control.arena_info.listeners.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.USER_TAG"
}

### gui.battle_control.arena_info.listeners.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.USER_TAG"
}

### gui.battle_control.arena_info.listeners.ViewPointsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ViewPointsListener__arena_onViewPoints", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

### gui.battle_control.arena_info.listeners.ViewPointsListener._ViewPointsListener__arena_onViewPoints

- Kind: method
- Signature: (self, viewPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ViewPointsListener"
}

### gui.battle_control.arena_info.listeners.ViewPointsListener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ViewPointsListener"
}

### gui.battle_control.arena_info.listeners.ViewPointsListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners.ViewPointsListener"
}

### gui.battle_control.arena_info.listeners._ADDITIONAL_LOAD_WAIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.arena_info.listeners._INFLUX_INVALIDATION_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.arena_info.listeners._LOAD_STATE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INFLUX_LOAD_COMPLETED", 
    "SPACE_LOAD_COMPLETED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.listeners._Listener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_arenaDP", 
    "_controllers", 
    "_invokeListenersMethod", 
    "_visitor", 
    "addController", 
    "clear", 
    "removeController", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.listeners._Listener._invokeListenersMethod

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._Listener"
}

### gui.battle_control.arena_info.listeners._Listener.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._Listener"
}

### gui.battle_control.arena_info.listeners._Listener.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._Listener"
}

### gui.battle_control.arena_info.listeners._Listener.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._Listener"
}

### gui.battle_control.arena_info.listeners._Listener.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._Listener"
}

### gui.battle_control.arena_info.listeners._Listener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._Listener"
}

### gui.battle_control.arena_info.listeners._MAX_PROGRESS_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.arena_info.listeners._PeriodAdditionalInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getWinStatus", 
    "getWinnerTeam", 
    "isExtermination"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._PeriodAdditionalInfo"
  ]
}

### gui.battle_control.arena_info.listeners._PeriodAdditionalInfo.getWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._PeriodAdditionalInfo"
}

### gui.battle_control.arena_info.listeners._PeriodAdditionalInfo.getWinnerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._PeriodAdditionalInfo"
}

### gui.battle_control.arena_info.listeners._PeriodAdditionalInfo.isExtermination

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.listeners._PeriodAdditionalInfo"
}

### gui.battle_control.arena_info.listeners._SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.listeners._SPACE_INVALIDATION_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.arena_info.listeners._getPeriodAdditionalInfo

- Kind: function
- Signature: (arenaDP, period, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.listeners.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.listeners.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.arena_info.listeners.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.battle_control.arena_info.listeners.safeExecute

- Kind: function
- Signature: (function)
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

- gui.battle_control.arena_info.listeners.ArenaPeriodListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaPeriodListener._ArenaPeriodListener__arena_onPeriodChange (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaPeriodListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaPeriodListener._ArenaPeriodListener__setPeriodInfo (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaPeriodListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaPeriodListener.addController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaPeriodListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaPeriodListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaPeriodListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaPeriodListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaPeriodListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__clearInfluxCallback (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__clearSpaceCallback (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__loadCompleteDelayed (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__loadInfluxCallback (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__loadSpaceCallback (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onArenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onSpaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onSpaceLoadStarted (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener._ArenaSpaceLoadListener__onSpaceLoadUpdated (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener.addController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaSpaceLoadListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.ArenaTeamBasesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaTeamBasesListener._ArenaTeamBasesListener__arena_onPeriodChange (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaTeamBasesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaTeamBasesListener._ArenaTeamBasesListener__arena_onTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaTeamBasesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaTeamBasesListener._ArenaTeamBasesListener__arena_onTeamBasePointsUpdate (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaTeamBasesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaTeamBasesListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaTeamBasesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaTeamBasesListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaTeamBasesListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onAvatarReady (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onChatCommandTargetUpdate (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onChatCommandTriggered (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onFogOfWarEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onFogOfWarHiddenVehiclesSet (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onNewStatisticsReceived (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onNewVehicleListReceived (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onUpdatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleAdded (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleKilled (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleRecovered (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleStatisticsUpdate (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__arena_onVehicleUpdated (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__clearCallback (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__handleCallback (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener._ArenaVehiclesListener__setCallback (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener.addController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ArenaVehiclesListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ArenaVehiclesListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.ContactsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ContactsListener._ContactsListener__me_onBattleUserActionReceived (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ContactsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ContactsListener._ContactsListener__me_onUsersListReceived (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ContactsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ContactsListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ContactsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ContactsListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ContactsListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.INVALIDATE_OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.ListenersCollection — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ListenersCollection.addController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ListenersCollection — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ListenersCollection.clear (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ListenersCollection — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ListenersCollection.removeController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ListenersCollection — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ListenersCollection.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ListenersCollection — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ListenersCollection.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ListenersCollection — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__im_onInvitesListInited (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__im_onReceivedInviteModified (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__im_onSentInviteListModified (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__updateFilteredStatuses (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener._PersonalInvitationsListener__updateInvitationsStatuses (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener.addController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PersonalInvitationsListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — DECLARES_PROPERTY → gui.battle_control.arena_info.listeners.PersonalInvitationsListener.prbInvites (Runtime property descriptor)
- gui.battle_control.arena_info.listeners.PersonalInvitationsListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.PositionsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PositionsListener._PositionsListener__arena_onPositionsUpdated (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PositionsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PositionsListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PositionsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.PositionsListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.PositionsListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter._SquadInvitationsFilter__isInviteValid (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.addReceivedInvite (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.addSentInvite (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.filterReceivedInvites (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.filterSentInvites (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.isReceivingProhibited (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.isSendingProhibited (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.setArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.listeners.SquadInvitationsFilter.updatePersonalInfo (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.SquadInvitationsFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.USER_TAG — DECLARES_METHOD → gui.battle_control.arena_info.listeners.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.USER_TAG — DECLARES_METHOD → gui.battle_control.arena_info.listeners.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.USER_TAG — DECLARES_METHOD → gui.battle_control.arena_info.listeners.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.USER_TAG — DECLARES_METHOD → gui.battle_control.arena_info.listeners.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.ViewPointsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ViewPointsListener._ViewPointsListener__arena_onViewPoints (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ViewPointsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ViewPointsListener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ViewPointsListener — DECLARES_METHOD → gui.battle_control.arena_info.listeners.ViewPointsListener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners.ViewPointsListener — INHERITS → gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.arena_info.listeners._LOAD_STATE_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.listeners._Listener — DECLARES_METHOD → gui.battle_control.arena_info.listeners._Listener._invokeListenersMethod (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._Listener — DECLARES_METHOD → gui.battle_control.arena_info.listeners._Listener.addController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._Listener — DECLARES_METHOD → gui.battle_control.arena_info.listeners._Listener.clear (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._Listener — DECLARES_METHOD → gui.battle_control.arena_info.listeners._Listener.removeController (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._Listener — DECLARES_METHOD → gui.battle_control.arena_info.listeners._Listener.start (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._Listener — DECLARES_METHOD → gui.battle_control.arena_info.listeners._Listener.stop (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._Listener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.listeners._PeriodAdditionalInfo — DECLARES_METHOD → gui.battle_control.arena_info.listeners._PeriodAdditionalInfo.getWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._PeriodAdditionalInfo — DECLARES_METHOD → gui.battle_control.arena_info.listeners._PeriodAdditionalInfo.getWinnerTeam (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._PeriodAdditionalInfo — DECLARES_METHOD → gui.battle_control.arena_info.listeners._PeriodAdditionalInfo.isExtermination (Runtime class dictionary)
- gui.battle_control.arena_info.listeners._PeriodAdditionalInfo — INHERITS → gui.battle_control.arena_info.listeners._PeriodAdditionalInfo (Runtime class __bases__)
- gui.battle_control.arena_info.listeners._SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.listeners.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.battle_control.arena_info.listeners — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.arena_info.listeners — IMPORTS → functools (Runtime module namespace reference)
- gui.battle_control.arena_info.listeners — IMPORTS → operator (Runtime module namespace reference)
- gui.battle_control.arena_info.listeners — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:58Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 113 relationships.
