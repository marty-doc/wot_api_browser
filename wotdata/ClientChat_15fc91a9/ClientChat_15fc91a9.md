# ClientChat runtime API

- Module: ClientChat
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:23Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### ClientChat

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_ACTIONS", 
    "CHAT_COMMANDS", 
    "CHAT_RESPONSES", 
    "ChatCommandError", 
    "ChatCommandInCooldown", 
    "ChatError", 
    "ClientChat", 
    "Event", 
    "INVITE_TYPES", 
    "IS_CLIENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SYS_MESSAGE_TYPE", 
    "SequenceIDGenerator", 
    "USER_SEARCH_MODE", 
    "absolute_import", 
    "buildChatActionData", 
    "chat_shared", 
    "deque", 
    "isCommandMessage", 
    "parseCommandMessage", 
    "pickle", 
    "time", 
    "tm", 
    "zlib"
  ]
}

### ClientChat.ChatCommandError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

### ClientChat.ChatCommandError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ChatCommandError"
}

### ClientChat.ChatCommandInCooldown

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

### ClientChat.ChatError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChatError__get_message", 
    "_getMessage", 
    "message", 
    "messageArgs", 
    "response"
  ], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### ClientChat.ChatError._ChatError__get_message

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ChatError._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ChatError.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ChatError.messageArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ChatError.response

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

### ClientChat.ClientChat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_ClientChat__actionHandlers", 
    "_ClientChat__baseChannelChatCommand", 
    "_ClientChat__baseChatCommand", 
    "_ClientChat__baseInviteCommand", 
    "_ClientChat__dataProcessors", 
    "_ClientChat__dataTimeProcessor", 
    "_ClientChat__getChatActionCallbacks", 
    "_ClientChat__inviteDataTimeProcessor", 
    "_ClientChat__onReceiveInvite", 
    "_ClientChat__receiveStreamedData", 
    "_ClientChat__systemMessageTimeProcessor", 
    "_processChatError", 
    "acceptPrebattleInvite", 
    "acquireRequestID", 
    "addFriend", 
    "addIgnored", 
    "broadcast", 
    "createBarterInvite", 
    "createChatChannel", 
    "createPrebattleInvite", 
    "createPrivate", 
    "destroyChatChannel", 
    "enterChat", 
    "findChatChannels", 
    "findUsers", 
    "getActiveInvites", 
    "getArchiveInvites", 
    "getChannelInfoById", 
    "leaveChat", 
    "logVivoxLogin", 
    "onChatAction", 
    "onChatActionFailure", 
    "rejectInvite", 
    "removeFriend", 
    "removeIgnored", 
    "requestChatChannelMembers", 
    "requestChatChannelMembersCount", 
    "requestFriendStatus", 
    "requestLastSysMessages", 
    "requestSystemChatChannels", 
    "requestUsersRoster", 
    "requestVOIPCredentials", 
    "sendChannelChatCommand", 
    "setChatActionsCallbacks", 
    "subscribeChatAction", 
    "unsubscribeChatAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientChat.ClientChat._ClientChat__baseChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__baseChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__baseInviteCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__dataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__getChatActionCallbacks

- Kind: method
- Signature: (self, action, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__inviteDataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__onReceiveInvite

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__receiveStreamedData

- Kind: method
- Signature: (self, streamID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._ClientChat__systemMessageTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat._processChatError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.acceptPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.acquireRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.addFriend

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.addIgnored

- Kind: method
- Signature: (self, ignoredID, ignoredName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.broadcast

- Kind: method
- Signature: (self, channelId, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.createBarterInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.createChatChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.createPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.createPrivate

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.destroyChatChannel

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.enterChat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.findChatChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.findUsers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.getActiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.getArchiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.getChannelInfoById

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.leaveChat

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.onChatAction

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.onChatActionFailure

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.rejectInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.removeFriend

- Kind: method
- Signature: (self, friendID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.removeIgnored

- Kind: method
- Signature: (self, ignoredID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.requestChatChannelMembers

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.requestChatChannelMembersCount

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.requestFriendStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.requestLastSysMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.requestSystemChatChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.requestUsersRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.requestVOIPCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.sendChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.setChatActionsCallbacks

- Kind: method
- Signature: (self, callbacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.subscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.ClientChat.unsubscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.ClientChat"
}

### ClientChat.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ClientChat.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientChat.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientChat.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientChat.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientChat.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.SequenceIDGenerator"
}

### ClientChat.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.SequenceIDGenerator"
}

### ClientChat.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.SequenceIDGenerator"
}

### ClientChat.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientChat.SequenceIDGenerator"
}

### ClientChat.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.SequenceIDGenerator"
}

### ClientChat.USER_SEARCH_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "OFFLINE", 
    "ONLINE"
  ], 
  "bases": []
}

### ClientChat.buildChatActionData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientChat.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientChat.isCommandMessage

- Kind: function
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientChat.parseCommandMessage

- Kind: function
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

- ClientChat.ChatCommandError — DECLARES_METHOD → ClientChat.ChatCommandError._getMessage (Runtime class dictionary)
- ClientChat.ChatCommandError — INHERITS → chat_shared.ChatError (Runtime class __bases__)
- ClientChat.ChatCommandInCooldown — INHERITS → chat_shared.ChatCommandError (Runtime class __bases__)
- ClientChat.ChatError — DECLARES_METHOD → ClientChat.ChatError._ChatError__get_message (Runtime class dictionary)
- ClientChat.ChatError — DECLARES_METHOD → ClientChat.ChatError._getMessage (Runtime class dictionary)
- ClientChat.ChatError — DECLARES_PROPERTY → ClientChat.ChatError.message (Runtime property descriptor)
- ClientChat.ChatError — DECLARES_PROPERTY → ClientChat.ChatError.messageArgs (Runtime property descriptor)
- ClientChat.ChatError — DECLARES_PROPERTY → ClientChat.ChatError.response (Runtime property descriptor)
- ClientChat.ChatError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__baseChannelChatCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__baseChatCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__baseInviteCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__dataTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__getChatActionCallbacks (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__inviteDataTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__onReceiveInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__receiveStreamedData (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._ClientChat__systemMessageTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat._processChatError (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.acceptPrebattleInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.acquireRequestID (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.addFriend (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.addIgnored (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.broadcast (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createBarterInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createChatChannel (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createPrebattleInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.createPrivate (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.destroyChatChannel (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.enterChat (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.findChatChannels (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.findUsers (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.getActiveInvites (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.getArchiveInvites (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.getChannelInfoById (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.leaveChat (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.logVivoxLogin (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.onChatAction (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.onChatActionFailure (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.rejectInvite (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.removeFriend (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.removeIgnored (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestChatChannelMembers (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestChatChannelMembersCount (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestFriendStatus (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestLastSysMessages (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestSystemChatChannels (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestUsersRoster (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.requestVOIPCredentials (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.sendChannelChatCommand (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.setChatActionsCallbacks (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.subscribeChatAction (Runtime class dictionary)
- ClientChat.ClientChat — DECLARES_METHOD → ClientChat.ClientChat.unsubscribeChatAction (Runtime class dictionary)
- ClientChat.ClientChat — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientChat.SequenceIDGenerator — DECLARES_METHOD → ClientChat.SequenceIDGenerator.clear (Runtime class dictionary)
- ClientChat.SequenceIDGenerator — DECLARES_METHOD → ClientChat.SequenceIDGenerator.max (Runtime class dictionary)
- ClientChat.SequenceIDGenerator — DECLARES_METHOD → ClientChat.SequenceIDGenerator.next (Runtime class dictionary)
- ClientChat.SequenceIDGenerator — DECLARES_PROPERTY → ClientChat.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- ClientChat.SequenceIDGenerator — DECLARES_PROPERTY → ClientChat.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- ClientChat.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientChat.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientChat — IMPORTS → BigWorld (Runtime module namespace reference)
- ClientChat — IMPORTS → Event (Runtime module namespace reference)
- ClientChat — IMPORTS → chat_shared (Runtime module namespace reference)
- ClientChat — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- ClientChat — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- ClientChat — IMPORTS → time (Runtime module namespace reference)
- ClientChat — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:34Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 68 relationships.
