# messenger.proto.xmpp.messages runtime API

- Module: messenger.proto.xmpp.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:33Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "MessagesManager", 
    "absolute_import", 
    "chat_session", 
    "formatters", 
    "manager", 
    "muc", 
    "provider"
  ]
}

### messenger.proto.xmpp.messages.MessagesManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_MessagesManager__chatSessions", 
    "_MessagesManager__clearData", 
    "_MessagesManager__cooldown", 
    "_MessagesManager__cs_onChannelsRestoredFromCache", 
    "_MessagesManager__handleDisconnected", 
    "_MessagesManager__handleIQ", 
    "_MessagesManager__handleLogin", 
    "_MessagesManager__handleMessage", 
    "_MessagesManager__handleMessageError", 
    "_MessagesManager__handlePresence", 
    "_MessagesManager__handlePresenceError", 
    "_MessagesManager__limits", 
    "_MessagesManager__me_onUserActionReceived", 
    "_MessagesManager__me_onUserStatusUpdated", 
    "_MessagesManager__me_onUsersListReceived", 
    "_MessagesManager__msgFilters", 
    "_MessagesManager__muc", 
    "_MessagesManager__pending", 
    "_MessagesManager__receivedTags", 
    "_MessagesManager__setJoined", 
    "_addCommonChannelToStorage", 
    "_addSysChannelsToStorage", 
    "channelsStorage", 
    "clear", 
    "createUserRoom", 
    "isInCooldown", 
    "joinToMUC", 
    "leaveFromMUC", 
    "registerHandlers", 
    "requestChatSessionHistory", 
    "sendChatMessage", 
    "sendGroupChatMessage", 
    "sendNonFriendMessagesRestrictedNotification", 
    "sendPrivateMessagesRestrictedNotification", 
    "setFilters", 
    "startChatSession", 
    "stopChatSession", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache

- Kind: method
- Signature: (self, stateGenerator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleDisconnected

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessage

- Kind: method
- Signature: (self, _, msgType, body, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessageError

- Kind: method
- Signature: (self, _, __, ___, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserStatusUpdated

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._addCommonChannelToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager._addSysChannelsToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.createUserRoom

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.joinToMUC

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.leaveFromMUC

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.requestChatSessionHistory

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.sendChatMessage

- Kind: method
- Signature: (self, jid, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.sendGroupChatMessage

- Kind: method
- Signature: (self, jid, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.sendNonFriendMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.sendPrivateMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.setFilters

- Kind: method
- Signature: (self, msgFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.startChatSession

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.stopChatSession

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__clearData (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessageError (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserActionReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._MessagesManager__setJoined (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._addCommonChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager._addSysChannelsToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.createUserRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.isInCooldown (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.joinToMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.leaveFromMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.requestChatSessionHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.sendChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.sendGroupChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.startChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.stopChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.messages.MessagesManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.messages — IMPORTS → messenger.proto.xmpp.messages.chat_session (Runtime module namespace reference)
- messenger.proto.xmpp.messages — IMPORTS → messenger.proto.xmpp.messages.formatters (Runtime module namespace reference)
- messenger.proto.xmpp.messages — IMPORTS → messenger.proto.xmpp.messages.manager (Runtime module namespace reference)
- messenger.proto.xmpp.messages — IMPORTS → messenger.proto.xmpp.messages.muc (Runtime module namespace reference)
- messenger.proto.xmpp.messages — IMPORTS → messenger.proto.xmpp.messages.provider (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:33Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 36 relationships.
