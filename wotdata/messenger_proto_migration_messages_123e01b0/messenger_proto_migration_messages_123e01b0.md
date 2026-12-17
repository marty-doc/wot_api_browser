# messenger.proto.migration.messages runtime API

- Module: messenger.proto.migration.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:54Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### messenger.proto.migration.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BWMessagesManagerProxy", 
    "JID", 
    "MessagesManagerProxy", 
    "MigrationProxy", 
    "XMPPMessagesManagerProxy", 
    "absolute_import", 
    "bw_chat_string_utils", 
    "g_messengerEvents", 
    "xmpp_string_utils"
  ]
}

### messenger.proto.migration.messages.BWMessagesManagerProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createUserRoom", 
    "getSearchUserRoomsProcessor", 
    "getUserRoomValidator", 
    "joinToUserRoom"
  ], 
  "bases": [
    "messenger.proto.migration.messages.MessagesManagerProxy"
  ]
}

### messenger.proto.migration.messages.BWMessagesManagerProxy.createUserRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.BWMessagesManagerProxy.getSearchUserRoomsProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.BWMessagesManagerProxy.getUserRoomValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.BWMessagesManagerProxy.joinToUserRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "roomID", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.JID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_resource", 
    "getBareJID", 
    "getResource", 
    "setJID", 
    "setResource"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.BareJID"
  ]
}

### messenger.proto.migration.messages.JID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.JID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.JID.getResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.JID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.JID.setJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.JID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.JID.setResource

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.JID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.MessagesManagerProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createUserRoom", 
    "getSearchUserRoomsProcessor", 
    "getUserRoomValidator", 
    "joinToUserRoom"
  ], 
  "bases": [
    "messenger.proto.migration.proxy.MigrationProxy"
  ]
}

### messenger.proto.migration.messages.MessagesManagerProxy.createUserRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.MessagesManagerProxy.getSearchUserRoomsProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.MessagesManagerProxy.getUserRoomValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.MessagesManagerProxy.joinToUserRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "roomID", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.MigrationProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_proto", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.migration.messages.MigrationProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.MigrationProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/proxy.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.XMPPMessagesManagerProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createUserRoom", 
    "getSearchUserRoomsProcessor", 
    "getUserRoomValidator", 
    "joinToUserRoom"
  ], 
  "bases": [
    "messenger.proto.migration.messages.MessagesManagerProxy"
  ]
}

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.createUserRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.getSearchUserRoomsProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.getUserRoomValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.joinToUserRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "roomID", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/migration/messages.py", 
    "first_line": 63, 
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

- messenger.proto.migration.messages.BWMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.BWMessagesManagerProxy.createUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.BWMessagesManagerProxy.getSearchUserRoomsProcessor (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.BWMessagesManagerProxy.getUserRoomValidator (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.BWMessagesManagerProxy.joinToUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy — INHERITS → messenger.proto.migration.messages.MessagesManagerProxy (Runtime class __bases__)
- messenger.proto.migration.messages.JID — DECLARES_METHOD → messenger.proto.migration.messages.JID.getBareJID (Runtime class dictionary)
- messenger.proto.migration.messages.JID — DECLARES_METHOD → messenger.proto.migration.messages.JID.getResource (Runtime class dictionary)
- messenger.proto.migration.messages.JID — DECLARES_METHOD → messenger.proto.migration.messages.JID.setJID (Runtime class dictionary)
- messenger.proto.migration.messages.JID — DECLARES_METHOD → messenger.proto.migration.messages.JID.setResource (Runtime class dictionary)
- messenger.proto.migration.messages.JID — INHERITS → messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.migration.messages.MessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.MessagesManagerProxy.createUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.MessagesManagerProxy.getSearchUserRoomsProcessor (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.MessagesManagerProxy.getUserRoomValidator (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.MessagesManagerProxy.joinToUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy — INHERITS → messenger.proto.migration.proxy.MigrationProxy (Runtime class __bases__)
- messenger.proto.migration.messages.MigrationProxy — DECLARES_METHOD → messenger.proto.migration.messages.MigrationProxy.clear (Runtime class dictionary)
- messenger.proto.migration.messages.MigrationProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.XMPPMessagesManagerProxy.createUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.XMPPMessagesManagerProxy.getSearchUserRoomsProcessor (Runtime class dictionary)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.XMPPMessagesManagerProxy.getUserRoomValidator (Runtime class dictionary)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy — DECLARES_METHOD → messenger.proto.migration.messages.XMPPMessagesManagerProxy.joinToUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy — INHERITS → messenger.proto.migration.messages.MessagesManagerProxy (Runtime class __bases__)
- messenger.proto.migration.messages — IMPORTS → messenger.proto.bw.bw_chat_string_utils (Runtime module namespace reference)
- messenger.proto.migration.messages — IMPORTS → messenger.proto.xmpp.xmpp_string_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:54Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
