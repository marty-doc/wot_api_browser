# messenger.proto.bw.ChatActionsListener runtime API

- Module: messenger.proto.bw.ChatActionsListener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:21Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### messenger.proto.bw.ChatActionsListener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ChatActionsListener", 
    "LOG_ERROR", 
    "absolute_import", 
    "chatManager"
  ]
}

### messenger.proto.bw.ChatActionsListener.ChatActionsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addListener", 
    "handleChatActionFailureEvent", 
    "removeAllListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "cid"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.handleChatActionFailureEvent

- Kind: method
- Signature: (self, actionResponse, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionResponse", 
      "chatAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeAllListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "cid"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw/ChatActionsListener.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.ChatActionsListener.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw.ChatActionsListener.chatManager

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

- messenger.proto.bw.ChatActionsListener.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener — DECLARES_METHOD → messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChatActionsListener — EXPOSES_RUNTIME_INSTANCE → ChatManager.ChatManager (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:21Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.
