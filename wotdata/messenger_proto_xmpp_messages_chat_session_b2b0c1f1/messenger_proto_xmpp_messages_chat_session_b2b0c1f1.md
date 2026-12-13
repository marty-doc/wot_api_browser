# messenger.proto.xmpp.messages.chat_session runtime API

- Module: messenger.proto.xmpp.messages.chat_session
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:33Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.messages.chat_session

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BAN_REASON", 
    "BigWorld", 
    "CLIENT_ACTION_ID", 
    "ChannelsStorage", 
    "ChatMessage", 
    "ChatProvider", 
    "ChatSessionHistoryRequester", 
    "ChatSessionsProvider", 
    "ClientHolder", 
    "IGameSessionController", 
    "IQ_TYPE", 
    "MESSAGE_TYPE", 
    "MessengerStorageDescriptor", 
    "PRESENCE", 
    "PROTO_TYPE", 
    "R", 
    "SystemMessages", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "XmppCooldownManager", 
    "_HISTORY_RQ_STATE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "chat_ext", 
    "dependency", 
    "entities", 
    "errors", 
    "g_messengerEvents", 
    "g_settings", 
    "jid_entity", 
    "logging", 
    "operator", 
    "time", 
    "utils"
  ]
}

### messenger.proto.xmpp.messages.chat_session.BAN_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COUNTRY", 
    "OTHER", 
    "PARENTAL_CONTROL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

### messenger.proto.xmpp.messages.chat_session.ChatMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "accountAffiliation", 
    "accountDBID", 
    "accountName", 
    "accountRole", 
    "body", 
    "isFinalInHistory", 
    "isHistory", 
    "requestID", 
    "sentAt", 
    "state", 
    "uuid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session.ChatMessage.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatMessage"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_addChannel", 
    "_getChannelsIterator", 
    "_removeChannel", 
    "_repeatMessage", 
    "_searchChannel", 
    "addMessage", 
    "channelsStorage", 
    "clear", 
    "getChannelByJID", 
    "getChannelByName", 
    "handleIQ", 
    "handlePresence", 
    "hasChannel", 
    "playerCtx", 
    "release", 
    "restore", 
    "sendMessage", 
    "setUserAction", 
    "suspend", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider._addChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider._getChannelsIterator

- Kind: method
- Signature: (self, msgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider._removeChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider._repeatMessage

- Kind: method
- Signature: (self, channel, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByName

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.hasChannel

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.release

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.sendMessage

- Kind: method
- Signature: (self, jid, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.setUserAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ChatSessionHistoryRequester__callback", 
    "_ChatSessionHistoryRequester__doNextRequest", 
    "_ChatSessionHistoryRequester__setChannelHistory", 
    "addHistory", 
    "cancel", 
    "channelsStorage", 
    "clear", 
    "handleIQ", 
    "release", 
    "request", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__callback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__doNextRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__setChannelHistory

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.addHistory

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.cancel

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.request

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ChatSessionsProvider__addSession", 
    "_ChatSessionsProvider__gameSession", 
    "_ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText", 
    "_ChatSessionsProvider__getPrivateMessagesForbiddenText", 
    "_ChatSessionsProvider__historyRQ", 
    "_ChatSessionsProvider__removeSession", 
    "_repeatMessage", 
    "_searchChannel", 
    "addMessage", 
    "clear", 
    "handleIQ", 
    "release", 
    "requestHistory", 
    "restore", 
    "sendNonFriendMessagesRestrictedNotification", 
    "sendPrivateMessagesRestrictedNotification", 
    "setContactPresence", 
    "setUserAction", 
    "startSession", 
    "stopSession", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.provider.ChatProvider"
  ]
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__addSession

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__removeSession

- Kind: method
- Signature: (self, session)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._repeatMessage

- Kind: method
- Signature: (self, channel, body, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._searchChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.addMessage

- Kind: method
- Signature: (self, jid, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.requestHistory

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.restore

- Kind: method
- Signature: (self, jid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setContactPresence

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setUserAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.startSession

- Kind: method
- Signature: (self, jid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.stopSession

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ClientHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

### messenger.proto.xmpp.messages.chat_session.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

### messenger.proto.xmpp.messages.chat_session.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

### messenger.proto.xmpp.messages.chat_session.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IQ_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session.MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor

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

### messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor"
}

### messenger.proto.xmpp.messages.chat_session.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session.PROTO_TYPE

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

### messenger.proto.xmpp.messages.chat_session.USER_ACTION_ID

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

### messenger.proto.xmpp.messages.chat_session.USER_TAG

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

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

### messenger.proto.xmpp.messages.chat_session.XmppCooldownManager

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

### messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.XmppCooldownManager"
}

### messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.XmppCooldownManager"
}

### messenger.proto.xmpp.messages.chat_session._HISTORY_RQ_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWN", 
    "FREE", 
    "RESULT", 
    "UNAVAILABLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.chat_session._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.messages.chat_session.BAN_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatMessage — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatMessage.isHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider._addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider._getChannelsIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider._removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByName (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.hasChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__callback (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__doNextRequest (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__setChannelHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.addHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.cancel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.request (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__addSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__removeSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.requestHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setContactPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.startSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.stopSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider — INHERITS → messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.IGameSessionController.getKickAtTime (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.battlesCount (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.isAdult (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlActive (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.lastBanMsg (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionDuration (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — DECLARES_PROPERTY → messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.XmppCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session._HISTORY_RQ_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → gui.shared.utils (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → logging (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → messenger.proto.xmpp.jid (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → operator (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:33Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 116 relationships.
