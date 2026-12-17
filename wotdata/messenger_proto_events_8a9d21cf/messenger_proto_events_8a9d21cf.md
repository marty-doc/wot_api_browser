# messenger.proto.events runtime API

- Module: messenger.proto.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:50Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### messenger.proto.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ChannelEvents", 
    "Event", 
    "MemberEvents", 
    "_ChannelsSharedEvents", 
    "_MessengerEvents", 
    "_ServiceChannelEvents", 
    "_ShadowEvents", 
    "_UsersSharedEvents", 
    "_VOIPSharedEvents", 
    "absolute_import", 
    "g_messengerEvents"
  ]
}

### messenger.proto.events.ChannelEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChannelEvents__eventManager", 
    "clear", 
    "onChannelInfoUpdated", 
    "onConnectStateChanged", 
    "onMemberStatusChanged", 
    "onMembersListChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events.ChannelEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events.ChannelEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.events.MemberEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MemberEvents__eventManager", 
    "clear", 
    "onMemberStatusChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events.MemberEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events.MemberEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.events._ChannelsSharedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ChannelsSharedEvents__eventManager", 
    "clear", 
    "onChannelDestroyed", 
    "onChannelInfoUpdated", 
    "onChannelInited", 
    "onCommandReceived", 
    "onConnectStateChanged", 
    "onConnectingToSecureChannel", 
    "onHistoryReceived", 
    "onMessageReceived", 
    "onPlayerEnterChannelByAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events._ChannelsSharedEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events._ChannelsSharedEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.events._MessengerEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_MessengerEvents__channels", 
    "_MessengerEvents__serviceChannel", 
    "_MessengerEvents__shadow", 
    "_MessengerEvents__users", 
    "_MessengerEvents__voip", 
    "channels", 
    "clear", 
    "onCustomMessage", 
    "onErrorReceived", 
    "onLockPopUpMessages", 
    "onPluginConnectFailed", 
    "onPluginConnected", 
    "onPluginDisconnected", 
    "onUnlockPopUpMessages", 
    "serviceChannel", 
    "shadow", 
    "users", 
    "voip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events._MessengerEvents.channels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

### messenger.proto.events._MessengerEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events._MessengerEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.events._MessengerEvents.serviceChannel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

### messenger.proto.events._MessengerEvents.shadow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

### messenger.proto.events._MessengerEvents.users

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

### messenger.proto.events._MessengerEvents.voip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

### messenger.proto.events._ServiceChannelEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ServiceChannelEvents__eventManager", 
    "clear", 
    "onChatMessageReceived", 
    "onClientMessageReceived", 
    "onCustomMessageDataReceived", 
    "onServerMessageReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events._ServiceChannelEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events._ServiceChannelEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.events._ShadowEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ShadowEvents__eventManager", 
    "clear", 
    "onActionDone", 
    "onActionFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events._ShadowEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events._ShadowEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.events._UsersSharedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_UsersSharedEvents__eventManager", 
    "clear", 
    "onBattleUserActionReceived", 
    "onClanMembersListChanged", 
    "onEmptyGroupsChanged", 
    "onFindUsersComplete", 
    "onFindUsersFailed", 
    "onFriendsReceived", 
    "onFriendshipRequestsAdded", 
    "onFriendshipRequestsUpdated", 
    "onIgnoredReceived", 
    "onMutedReceived", 
    "onNotesListReceived", 
    "onUserActionReceived", 
    "onUserStatusUpdated", 
    "onUsersListReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events._UsersSharedEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events._UsersSharedEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.events._VOIPSharedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VOIPSharedEvents__eventManager", 
    "clear", 
    "onCaptureDeviceSetFailed", 
    "onChannelAvailable", 
    "onChannelEntered", 
    "onChannelLeft", 
    "onChannelLost", 
    "onCredentialFailed", 
    "onCredentialReceived", 
    "onPlayerSpeaking", 
    "onVoiceChatInitFailed", 
    "onVoiceChatInitSucceeded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.events._VOIPSharedEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.events._VOIPSharedEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/events.py", 
    "first_line": 173, 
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

- messenger.proto.events.ChannelEvents — DECLARES_METHOD → messenger.proto.events.ChannelEvents.clear (Runtime class dictionary)
- messenger.proto.events.ChannelEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events.MemberEvents — DECLARES_METHOD → messenger.proto.events.MemberEvents.clear (Runtime class dictionary)
- messenger.proto.events.MemberEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events._ChannelsSharedEvents — DECLARES_METHOD → messenger.proto.events._ChannelsSharedEvents.clear (Runtime class dictionary)
- messenger.proto.events._ChannelsSharedEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events._MessengerEvents — DECLARES_METHOD → messenger.proto.events._MessengerEvents.clear (Runtime class dictionary)
- messenger.proto.events._MessengerEvents — DECLARES_PROPERTY → messenger.proto.events._MessengerEvents.channels (Runtime property descriptor)
- messenger.proto.events._MessengerEvents — DECLARES_PROPERTY → messenger.proto.events._MessengerEvents.serviceChannel (Runtime property descriptor)
- messenger.proto.events._MessengerEvents — DECLARES_PROPERTY → messenger.proto.events._MessengerEvents.shadow (Runtime property descriptor)
- messenger.proto.events._MessengerEvents — DECLARES_PROPERTY → messenger.proto.events._MessengerEvents.users (Runtime property descriptor)
- messenger.proto.events._MessengerEvents — DECLARES_PROPERTY → messenger.proto.events._MessengerEvents.voip (Runtime property descriptor)
- messenger.proto.events._MessengerEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events._ServiceChannelEvents — DECLARES_METHOD → messenger.proto.events._ServiceChannelEvents.clear (Runtime class dictionary)
- messenger.proto.events._ServiceChannelEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events._ShadowEvents — DECLARES_METHOD → messenger.proto.events._ShadowEvents.clear (Runtime class dictionary)
- messenger.proto.events._ShadowEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events._UsersSharedEvents — DECLARES_METHOD → messenger.proto.events._UsersSharedEvents.clear (Runtime class dictionary)
- messenger.proto.events._UsersSharedEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events._VOIPSharedEvents — DECLARES_METHOD → messenger.proto.events._VOIPSharedEvents.clear (Runtime class dictionary)
- messenger.proto.events._VOIPSharedEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.events — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:50Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 22 relationships.
