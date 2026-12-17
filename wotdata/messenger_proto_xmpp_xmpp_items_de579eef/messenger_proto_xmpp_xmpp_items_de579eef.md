# messenger.proto.xmpp.xmpp_items runtime API

- Module: messenger.proto.xmpp.xmpp_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:49Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.xmpp_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BlockItem", 
    "ContactItem", 
    "PRESENCE", 
    "ResourceDictionary", 
    "RosterBlockItem", 
    "RosterItem", 
    "SubPendingItem", 
    "XMPP_ITEM_TYPE", 
    "_SUB", 
    "_SUB_NAMES", 
    "_SUB_TAGS", 
    "_SUB_TO_TAGS", 
    "_SUPPORTED_ITEMS", 
    "_SUPPORTED_ITEM_TYPE_TO_CLASS", 
    "_TAG", 
    "absolute_import", 
    "createItem", 
    "makeContactJID", 
    "time"
  ]
}

### messenger.proto.xmpp.xmpp_items.BlockItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_setResource", 
    "getItemType", 
    "isOnline", 
    "setTrusted"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

### messenger.proto.xmpp.xmpp_items.BlockItem._setResource

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.BlockItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.BlockItem.isOnline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOnlineInBW"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.BlockItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_jid", 
    "_removeResource", 
    "_resources", 
    "_setResource", 
    "_sub", 
    "_tags", 
    "_trusted", 
    "clear", 
    "getClientInfo", 
    "getGroups", 
    "getItemType", 
    "getJID", 
    "getPresence", 
    "getResources", 
    "getSubscription", 
    "getSubscriptionFrom", 
    "getSubscriptionTo", 
    "getTags", 
    "isOnline", 
    "isTrusted", 
    "removeTags", 
    "replace", 
    "setTrusted", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_items.ContactItem._removeResource

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem._setResource

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.isOnline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOnlineInBW"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.isTrusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.removeTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.replace

- Kind: method
- Signature: (self, newItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ContactItem.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.xmpp_items.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ResourceDictionary__highest", 
    "_ResourceDictionary__initHighestData", 
    "_ResourceDictionary__resources", 
    "clear", 
    "getHighestPriority", 
    "getHighestPriorityID", 
    "getTags", 
    "isEmpty", 
    "removeResource", 
    "setResource"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary._ResourceDictionary__initHighestData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriorityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.removeResource

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.setResource

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterBlockItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_rosterItem", 
    "getItemType", 
    "getRosterGroups", 
    "getSubscription", 
    "replace", 
    "update"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.BlockItem"
  ]
}

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.getRosterGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.getSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.replace

- Kind: method
- Signature: (self, newItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_groups", 
    "_updateSubTags", 
    "getGroups", 
    "getItemType", 
    "getJID", 
    "getPresence", 
    "getTags", 
    "replace", 
    "setTrusted", 
    "update"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

### messenger.proto.xmpp.xmpp_items.RosterItem._updateSubTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.getPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.replace

- Kind: method
- Signature: (self, newItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.RosterItem.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.xmpp_items.SubPendingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_receivedAt", 
    "getItemType", 
    "receivedAt", 
    "setTrusted"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

### messenger.proto.xmpp.xmpp_items.SubPendingItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.SubPendingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.SubPendingItem.receivedAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.SubPendingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.SubPendingItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items.SubPendingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.XMPP_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_ITEMS", 
    "EMPTY_ITEM", 
    "PERSISTENT_BLOCKING_LIST", 
    "ROSTER_BLOCK_ITEM", 
    "ROSTER_BLOCK_ITEMS", 
    "ROSTER_ITEM", 
    "ROSTER_ITEMS", 
    "ROSTER_LIST", 
    "SUB_PENDING", 
    "SUB_PENDING_ITEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_items._SUB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "PENDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_items._TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_items._TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items._TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items._TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items._TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.createItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "databaseID", 
      "itemType", 
      "trusted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "True"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_items.makeContactJID

- Kind: function
- Signature: (dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 224, 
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

- messenger.proto.xmpp.xmpp_items.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.BlockItem._setResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.BlockItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.BlockItem.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.BlockItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem — INHERITS → messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem._removeResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem._setResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getJID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getPresence (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getResources (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionFrom (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionTo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.isTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ContactItem.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary._ResourceDictionary__initHighestData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriority (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriorityID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary.isEmpty (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary.removeResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.ResourceDictionary.setResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterBlockItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterBlockItem.getRosterGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterBlockItem.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterBlockItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterBlockItem.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem — INHERITS → messenger.proto.xmpp.xmpp_items.BlockItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem._updateSubTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.getJID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.getPresence (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.RosterItem.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem — INHERITS → messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.SubPendingItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.SubPendingItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.SubPendingItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.SubPendingItem.receivedAt (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.SubPendingItem — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items.SubPendingItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.SubPendingItem — INHERITS → messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items._SUB — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items._TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items._TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items._TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items._TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG — DECLARES_METHOD → messenger.proto.xmpp.xmpp_items._TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:49Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 63 relationships.
