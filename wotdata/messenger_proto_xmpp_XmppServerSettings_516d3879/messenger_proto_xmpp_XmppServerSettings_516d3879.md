# messenger.proto.xmpp.XmppServerSettings runtime API

- Module: messenger.proto.xmpp.XmppServerSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:55Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.XmppServerSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CONNECTION_IMPL_TYPE", 
    "ConnectionsIterator", 
    "ContactJID", 
    "IProtoSettings", 
    "LOG_ERROR", 
    "SoftException", 
    "XmppServerSettings", 
    "_NUMBER_OF_ITEMS_IN_SAMPLE", 
    "_makeSample", 
    "_validateConnection", 
    "absolute_import", 
    "getPlayerDatabaseID", 
    "lfilter", 
    "random", 
    "viewitems"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.CONNECTION_IMPL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BOSH", 
    "TCP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "hasNext", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.hasNext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.ContactJID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getBareJID"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.JID", 
    "messenger.proto.xmpp.jid._DatabaseIDGetter"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.ContactJID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ContactJID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.LOG_ERROR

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

### messenger.proto.xmpp.XmppServerSettings.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "altConnections", 
    "boshConnections", 
    "clear", 
    "connections", 
    "domain", 
    "enabled", 
    "getChannelByType", 
    "getConnectionsIterator", 
    "getFullJID", 
    "isEnabled", 
    "isMucServiceAllowed", 
    "mucServices", 
    "port", 
    "resource", 
    "update", 
    "userRoomsService"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getChannelByType

- Kind: method
- Signature: (self, channelType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getConnectionsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getFullJID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isMucServiceAllowed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "service", 
      "hostname"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.userRoomsService

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

### messenger.proto.xmpp.XmppServerSettings._NUMBER_OF_ITEMS_IN_SAMPLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.XmppServerSettings._makeSample

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings._validateConnection

- Kind: function
- Signature: (record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppServerSettings.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppServerSettings.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.XmppServerSettings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.XmppServerSettings.CONNECTION_IMPL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.hasNext (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.next (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.ContactJID — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.ContactJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.ContactJID — INHERITS → messenger.proto.xmpp.jid.JID (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.ContactJID — INHERITS → messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getChannelByType (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getConnectionsIterator (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getFullJID (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isMucServiceAllowed (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_METHOD → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.update (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — DECLARES_PROPERTY → messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.userRoomsService (Runtime property descriptor)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:55Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 23 relationships.
