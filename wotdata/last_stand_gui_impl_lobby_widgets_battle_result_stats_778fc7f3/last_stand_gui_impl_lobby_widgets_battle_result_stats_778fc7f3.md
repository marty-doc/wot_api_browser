# last_stand.gui.impl.lobby.widgets.battle_result_stats runtime API

- Module: last_stand.gui.impl.lobby.widgets.battle_result_stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:20Z
- Symbols: 290
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.widgets.battle_result_stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "BackportContextMenuWindow", 
    "BattleResultStats", 
    "CallbackDelayer", 
    "ColumnEnum", 
    "DEATH_REASON_ALIVE", 
    "EventStatsTeamMemberModel", 
    "EventStatsViewModel", 
    "IBattleResultsService", 
    "IGlobalListener", 
    "ILSController", 
    "ILobbyContext", 
    "IPlatoonController", 
    "LS_CM_HANDLER_TYPE", 
    "MessengerStorageDescriptor", 
    "PRB_INVITE_STATE", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "PrbAction", 
    "R", 
    "SharedUserEntity", 
    "TeamMemberBanType", 
    "USER_TAG", 
    "UserClanInfo", 
    "UserEntityScope", 
    "UsersStorage", 
    "VEHICLE_TAGS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowStatus", 
    "_CHECK_FRIEND_TIMEOUT", 
    "_DEFAULT_CONTEXT_MENU_PLAYER_ID", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "createContextMenuData", 
    "dependency", 
    "g_messengerEvents", 
    "logging", 
    "prbInvitesProperty", 
    "proto_getter"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_BattleResultStats__canCreateSquad", 
    "_BattleResultStats__checkFriendOnDelay", 
    "_BattleResultStats__checkUserStatusUpdate", 
    "_BattleResultStats__fillViewModel", 
    "_BattleResultStats__isFriend", 
    "_BattleResultStats__isPlayerInIgnoreList", 
    "_BattleResultStats__isPlayerInSquad", 
    "_BattleResultStats__isRequestFriendSent", 
    "_BattleResultStats__isRequestSquadSent", 
    "_BattleResultStats__makeTeamMemberModel", 
    "_BattleResultStats__onStatusChangedContextMenu", 
    "_BattleResultStats__setColumns", 
    "_BattleResultStats__setStatusPlatoonRequestSent", 
    "_BattleResultStats__updateView", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addEventListeners", 
    "_finalize", 
    "_onLoading", 
    "_onMembersSquadUpdate", 
    "_onSentInviteListModified", 
    "_onUserActionReceived", 
    "_onUserStatusUpdated", 
    "_removeEventListeners", 
    "_removeFromBlacklist", 
    "_sendFriendRequest", 
    "_sendPlatoonInvitation", 
    "battleResults", 
    "createContextMenu", 
    "lobbyContext", 
    "lsCtrl", 
    "platoonCtrl", 
    "prbInvites", 
    "proto", 
    "usersStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkFriendOnDelay

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkUserStatusUpdate

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__fillViewModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isFriend

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInIgnoreList

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInSquad

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestFriendSent

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestSquadSent

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__makeTeamMemberModel

- Kind: method
- Signature: (self, idx, playerVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setColumns

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setStatusPlatoonRequestSent

- Kind: method
- Signature: (self, dbID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._addEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onMembersSquadUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onSentInviteListModified

- Kind: method
- Signature: (self, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserActionReceived

- Kind: method
- Signature: (self, _, user, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeEventListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeFromBlacklist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendFriendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendPlatoonInvitation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ASSIST", 
    "BLOCKED", 
    "DAMAGE", 
    "KEYS", 
    "KILLS", 
    "PLACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIsBlacklisted", 
    "getIsFriendRequestSent", 
    "getIsInFriendList", 
    "getIsPlatoonRequestCanMade", 
    "getIsPlatoonRequestInSquad", 
    "getIsPlatoonRequestSent", 
    "setIsBlacklisted", 
    "setIsFriendRequestSent", 
    "setIsInFriendList", 
    "setIsPlatoonRequestCanMade", 
    "setIsPlatoonRequestInSquad", 
    "setIsPlatoonRequestSent"
  ], 
  "bases": [
    "last_stand.gui.impl.gen.view_models.views.common.base_team_member_model.BaseTeamMemberModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsBlacklisted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsFriendRequestSent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsInFriendList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsBlacklisted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsFriendRequestSent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsInFriendList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "columnSettings", 
    "getClientArenaIdx", 
    "getColumnSettingsType", 
    "getContextMenuPlayerId", 
    "getTeam", 
    "getTeamType", 
    "onPlayerClick", 
    "onRemoveFromBlacklist", 
    "onSendFriendRequest", 
    "onSendPlatoonInvitation", 
    "setClientArenaIdx", 
    "setContextMenuPlayerId", 
    "setTeam"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.columnSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getClientArenaIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getColumnSettingsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getContextMenuPlayerId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeamType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setClientArenaIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setContextMenuPlayerId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setTeam

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener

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

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.LS_CM_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_BATTLE_RESULTS", 
    "TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ACCEPTED", 
    "DECLINED", 
    "ERROR", 
    "EXPIRED", 
    "OLD_MAPPING", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED", 
    "getFromNewState", 
    "getFromOldState"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromNewState

- Kind: method
- Signature: (cls, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromOldState

- Kind: method
- Signature: (cls, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BANNED", 
    "NOTBANNED", 
    "WARNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG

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

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserEntityScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats._CHECK_FRIEND_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats._DEFAULT_CONTEXT_MENU_PLAYER_ID

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.prbInvitesProperty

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

### last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__canCreateSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkFriendOnDelay (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkUserStatusUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isFriend (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInIgnoreList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestFriendSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestSquadSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__makeTeamMemberModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__onStatusChangedContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setColumns (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setStatusPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__updateView (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._addEventListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onMembersSquadUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onSentInviteListModified (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserActionReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserStatusUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeEventListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeFromBlacklist (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendFriendRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendPlatoonInvitation (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.prbInvites (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel — INHERITS → last_stand.gui.impl.gen.view_models.views.common.base_team_member_model.BaseTeamMemberModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getColumnSettingsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeamType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.columnSettings (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getResultsVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.postResult (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestEmblem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestResults (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.LS_CM_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor.get (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromNewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromOldState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.getGOS (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.isOnline (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterSharedTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.isInClan (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserEntityScope — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getCachedData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getServerRevKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._setCachedData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addEmptyGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.all (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clearBreakers (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getEmptyGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroupsDict (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getOpenedGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUserGuiType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isClanMember (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupEmpty (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.markAsBreaker (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.reduce (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setClanMembersList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setOpenedGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.switch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags.getViewType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter.get (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.battle_result_stats — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.battle_result_stats — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:20Z | runtime_introspection | Read-only REPL inventory: 290 symbols and 296 relationships.
