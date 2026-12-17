# messenger.proto.xmpp.messages.formatters runtime API

- Module: messenger.proto.xmpp.messages.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:38Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.messages.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LobbyMessageBuilder", 
    "USER_GUI_TYPE", 
    "XMPP_MUC_USER_GUI_TYPE_OVERRIDE_TRIGGER", 
    "XMPP_MUC_USER_TEMPLATE_GROUPS", 
    "XMPP_MUC_USER_TYPE_PRIORITY", 
    "XmppLobbyMessageBuilder", 
    "XmppLobbyUsersChatBuilder", 
    "absolute_import"
  ]
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "build", 
    "getGroup", 
    "getGuiType", 
    "lobbyContext", 
    "setGroup", 
    "setGuiType", 
    "setName", 
    "setText", 
    "setTime", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setGroup

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setGuiType

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "nickName", 
      "clanAbbrev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setTime

- Kind: method
- Signature: (self, time_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.USER_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.messages.formatters.XMPP_MUC_USER_GUI_TYPE_OVERRIDE_TRIGGER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_XmppLobbyMessageBuilder__affiliation", 
    "_XmppLobbyMessageBuilder__role", 
    "_XmppLobbyMessageBuilder__updateTemplateKey", 
    "setAffiliation", 
    "setRole"
  ], 
  "bases": [
    "messenger.formatters.chat_message.LobbyMessageBuilder"
  ]
}

### messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder._XmppLobbyMessageBuilder__updateTemplateKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder.setAffiliation

- Kind: method
- Signature: (self, affiliation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "affiliation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder.setRole

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setAffiliation", 
    "setRole"
  ], 
  "bases": [
    "messenger.formatters.chat_message.LobbyMessageBuilder"
  ]
}

### messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder.setAffiliation

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder.setRole

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 71, 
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

- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.build (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setName (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setText (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder.setTime (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.LobbyMessageBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.formatters.USER_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder._XmppLobbyMessageBuilder__updateTemplateKey (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder.setAffiliation (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder.setRole (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.XmppLobbyMessageBuilder — INHERITS → messenger.formatters.chat_message.LobbyMessageBuilder (Runtime class __bases__)
- messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder.setAffiliation (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder — DECLARES_METHOD → messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder.setRole (Runtime class dictionary)
- messenger.proto.xmpp.messages.formatters.XmppLobbyUsersChatBuilder — INHERITS → messenger.formatters.chat_message.LobbyMessageBuilder (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:38Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 17 relationships.
