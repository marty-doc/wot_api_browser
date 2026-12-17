# ChatManager runtime API

- Module: ChatManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:29Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### ChatManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CHAT_ACTIONS", 
    "CHAT_CHANNEL_BATTLE", 
    "CHAT_CHANNEL_BATTLE_TEAM", 
    "ChatManager", 
    "Event", 
    "Singleton", 
    "absolute_import", 
    "chatManager"
  ]
}

### ChatManager.CHAT_CHANNEL_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ChatManager.CHAT_CHANNEL_BATTLE_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ChatManager.ChatManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ChatManager__cleanupMyCallbacks", 
    "_ChatManager__getChatActionCallbacks", 
    "_ChatManager__onChannelsListReceived", 
    "_ChatManager__setProxyChatActionsCallbacks", 
    "_ChatManager__setupMyCallbacks", 
    "_singleton_init", 
    "instance", 
    "subscribeChatAction", 
    "switchPlayerProxy", 
    "unsubcribeAllChatActions", 
    "unsubscribeChatAction"
  ], 
  "bases": [
    "Singleton.Singleton"
  ]
}

### ChatManager.ChatManager._ChatManager__cleanupMyCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager._ChatManager__getChatActionCallbacks

- Kind: method
- Signature: (self, action, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager._ChatManager__onChannelsListReceived

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatActionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager._ChatManager__setProxyChatActionsCallbacks

- Kind: method
- Signature: (self, callbacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callbacks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager._ChatManager__setupMyCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager._singleton_init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager.subscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager.switchPlayerProxy

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager.unsubcribeAllChatActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.ChatManager.unsubscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.ChatManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/ChatManager.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ChatManager.Singleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_singleton_init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ChatManager.Singleton._singleton_init

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ChatManager.Singleton", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/Singleton.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ChatManager.chatManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "battleCommonChannelID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "playerProxy", 
      "type": "Account.PlayerAccount"
    }, 
    {
      "name": "_ChatManager__chatActionCallbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "battleTeamChannelID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ChatManager.ChatManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager._ChatManager__cleanupMyCallbacks (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager._ChatManager__getChatActionCallbacks (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager._ChatManager__onChannelsListReceived (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager._ChatManager__setProxyChatActionsCallbacks (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager._ChatManager__setupMyCallbacks (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager._singleton_init (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager.instance (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager.subscribeChatAction (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager.switchPlayerProxy (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager.unsubcribeAllChatActions (Runtime class dictionary)
- ChatManager.ChatManager — DECLARES_METHOD → ChatManager.ChatManager.unsubscribeChatAction (Runtime class dictionary)
- ChatManager.ChatManager — INHERITS → Singleton.Singleton (Runtime class __bases__)
- ChatManager.Singleton — DECLARES_METHOD → ChatManager.Singleton._singleton_init (Runtime class dictionary)
- ChatManager.Singleton — INHERITS → __builtin__.object (Runtime class __bases__)
- ChatManager — EXPOSES_RUNTIME_INSTANCE → ChatManager.ChatManager (Instance found in module global namespace)
- ChatManager — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:29Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
