# messenger.proto.xmpp.extensions.shared_queries runtime API

- Module: messenger.proto.xmpp.extensions.shared_queries
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:26Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.shared_queries

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MessageQuery", 
    "PresenceQuery", 
    "PyQuery", 
    "WgClientExtension", 
    "absolute_import"
  ]
}

### messenger.proto.xmpp.extensions.shared_queries.MessageQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_body", 
    "getBody"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.shared_queries.MessageQuery.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.MessageQuery", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_queries.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getStatus", 
    "isMucNsUsed", 
    "setArenaGuiLabel", 
    "setGameServerHost", 
    "setIgrID", 
    "setIgrRoomID"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_queries.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.isMucNsUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_queries.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setArenaGuiLabel

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_queries.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setGameServerHost

- Kind: method
- Signature: (self, host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "host"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_queries.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrID

- Kind: method
- Signature: (self, igrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "igrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_queries.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrRoomID

- Kind: method
- Signature: (self, igrRoomID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "igrRoomID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_queries.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PyQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ext", 
    "_to", 
    "_type", 
    "getTag", 
    "getTo", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PyQuery", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PyQuery", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.PyQuery.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PyQuery", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag", 
    "setArenaGuiLabel", 
    "setGameServerHost", 
    "setIgrID", 
    "setIgrRoomID"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setArenaGuiLabel

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setGameServerHost

- Kind: method
- Signature: (self, host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "host"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrID

- Kind: method
- Signature: (self, igrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "igrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrRoomID

- Kind: method
- Signature: (self, igrRoomID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "igrRoomID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 77, 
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

- messenger.proto.xmpp.extensions.shared_queries.MessageQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.MessageQuery.getBody (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.MessageQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.getStatus (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.isMucNsUsed (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setArenaGuiLabel (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setGameServerHost (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrRoomID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setArenaGuiLabel (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setGameServerHost (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrRoomID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:26Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
