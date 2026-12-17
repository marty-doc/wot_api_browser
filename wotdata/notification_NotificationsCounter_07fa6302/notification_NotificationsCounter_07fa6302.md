# notification.NotificationsCounter runtime API

- Module: notification.NotificationsCounter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:44Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### notification.NotificationsCounter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NotificationGroup", 
    "NotificationsCounter", 
    "PROTO_TYPE", 
    "_COUNT_ONLY_ONCE_INDEX", 
    "_CounterCollection", 
    "_GroupCounter", 
    "_InfoGroupCounter", 
    "_InviteGroupCounter", 
    "_OfferGroupCounter", 
    "absolute_import", 
    "prbInvitesProperty", 
    "proto_getter"
  ]
}

### notification.NotificationsCounter.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationsCounter.NotificationsCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "notification.NotificationsCounter._CounterCollection"
  ]
}

### notification.NotificationsCounter.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### notification.NotificationsCounter._COUNT_ONLY_ONCE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### notification.NotificationsCounter._CounterCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addNotification", 
    "clear", 
    "count", 
    "removeNotification", 
    "reset", 
    "resetUnreadCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationsCounter._CounterCollection.addNotification

- Kind: method
- Signature: (self, group, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._CounterCollection", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "group", 
      "typeID", 
      "entityID", 
      "countOnlyOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._CounterCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._CounterCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._CounterCollection.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._CounterCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._CounterCollection.removeNotification

- Kind: method
- Signature: (self, group, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._CounterCollection", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "group", 
      "typeID", 
      "entityID", 
      "countOnlyOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._CounterCollection.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._CounterCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._CounterCollection.resetUnreadCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._CounterCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._GroupCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addNotification", 
    "count", 
    "getGroupID", 
    "removeNotification", 
    "reset", 
    "resetUnreadCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationsCounter._GroupCounter.addNotification

- Kind: method
- Signature: (self, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._GroupCounter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "countOnlyOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._GroupCounter.count

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._GroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._GroupCounter.getGroupID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._GroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._GroupCounter.removeNotification

- Kind: method
- Signature: (self, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._GroupCounter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "countOnlyOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._GroupCounter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._GroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._GroupCounter.resetUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._GroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._InfoGroupCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getGroupID", 
    "proto", 
    "resetUnreadCount"
  ], 
  "bases": [
    "notification.NotificationsCounter._GroupCounter"
  ]
}

### notification.NotificationsCounter._InfoGroupCounter.getGroupID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._InfoGroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._InfoGroupCounter.resetUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._InfoGroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._InviteGroupCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getGroupID", 
    "prbInvites", 
    "resetUnreadCount"
  ], 
  "bases": [
    "notification.NotificationsCounter._GroupCounter"
  ]
}

### notification.NotificationsCounter._InviteGroupCounter.getGroupID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._InviteGroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._InviteGroupCounter.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationsCounter._InviteGroupCounter"
}

### notification.NotificationsCounter._InviteGroupCounter.resetUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._InviteGroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter._OfferGroupCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getGroupID"
  ], 
  "bases": [
    "notification.NotificationsCounter._GroupCounter"
  ]
}

### notification.NotificationsCounter._OfferGroupCounter.getGroupID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter._OfferGroupCounter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsCounter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationsCounter.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### notification.NotificationsCounter.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### notification.NotificationsCounter.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsCounter.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- notification.NotificationsCounter.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter.NotificationsCounter — INHERITS → notification.NotificationsCounter._CounterCollection (Runtime class __bases__)
- notification.NotificationsCounter.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter._CounterCollection — DECLARES_METHOD → notification.NotificationsCounter._CounterCollection.addNotification (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection — DECLARES_METHOD → notification.NotificationsCounter._CounterCollection.clear (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection — DECLARES_METHOD → notification.NotificationsCounter._CounterCollection.count (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection — DECLARES_METHOD → notification.NotificationsCounter._CounterCollection.removeNotification (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection — DECLARES_METHOD → notification.NotificationsCounter._CounterCollection.reset (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection — DECLARES_METHOD → notification.NotificationsCounter._CounterCollection.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter._GroupCounter — DECLARES_METHOD → notification.NotificationsCounter._GroupCounter.addNotification (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter — DECLARES_METHOD → notification.NotificationsCounter._GroupCounter.count (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter — DECLARES_METHOD → notification.NotificationsCounter._GroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter — DECLARES_METHOD → notification.NotificationsCounter._GroupCounter.removeNotification (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter — DECLARES_METHOD → notification.NotificationsCounter._GroupCounter.reset (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter — DECLARES_METHOD → notification.NotificationsCounter._GroupCounter.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter._InfoGroupCounter — DECLARES_METHOD → notification.NotificationsCounter._InfoGroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter._InfoGroupCounter — DECLARES_METHOD → notification.NotificationsCounter._InfoGroupCounter.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._InfoGroupCounter — INHERITS → notification.NotificationsCounter._GroupCounter (Runtime class __bases__)
- notification.NotificationsCounter._InviteGroupCounter — DECLARES_METHOD → notification.NotificationsCounter._InviteGroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter._InviteGroupCounter — DECLARES_METHOD → notification.NotificationsCounter._InviteGroupCounter.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._InviteGroupCounter — DECLARES_PROPERTY → notification.NotificationsCounter._InviteGroupCounter.prbInvites (Runtime property descriptor)
- notification.NotificationsCounter._InviteGroupCounter — INHERITS → notification.NotificationsCounter._GroupCounter (Runtime class __bases__)
- notification.NotificationsCounter._OfferGroupCounter — DECLARES_METHOD → notification.NotificationsCounter._OfferGroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter._OfferGroupCounter — INHERITS → notification.NotificationsCounter._GroupCounter (Runtime class __bases__)
- notification.NotificationsCounter.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- notification.NotificationsCounter.proto_getter — DECLARES_METHOD → notification.NotificationsCounter.proto_getter.get (Runtime class dictionary)
- notification.NotificationsCounter.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:44Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
