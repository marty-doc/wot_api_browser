# messenger.proto.xmpp.extensions.blocking_cmd runtime API

- Module: messenger.proto.xmpp.extensions.blocking_cmd
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:15Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.blocking_cmd

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BlockItemHandler", 
    "BlockItemQuery", 
    "BlockListHandler", 
    "BlockListQuery", 
    "ContactItemExtension", 
    "IQChildHandler", 
    "IQ_TYPE", 
    "PyExtension", 
    "PyQuery", 
    "UnblockItemHandler", 
    "UnblockItemQuery", 
    "_NS", 
    "_TAG", 
    "_createBlockItemExt", 
    "_createBlockListExt", 
    "_createUnblockItemExt", 
    "absolute_import"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.BlockItemHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.BlockItemQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.BlockListHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.BlockListQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_item.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_item.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_index", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.IQ_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_addChildToXPath", 
    "_addSuffixToXPath", 
    "_attributes", 
    "_children", 
    "_getChildData", 
    "_getChildTags", 
    "_getXPathAttr", 
    "_makeAttributesString", 
    "_makeChildrenString", 
    "_name", 
    "clear", 
    "getCData", 
    "getChild", 
    "getChildCount", 
    "getDefaultData", 
    "getName", 
    "getTag", 
    "getXPath", 
    "getXmlNs", 
    "parseTag", 
    "setAttribute", 
    "setChild", 
    "setXmlNs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addChildToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xPath", 
      "child", 
      "suffix"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addSuffixToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xPath", 
      "suffix"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pyGlooxTag", 
      "index", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyGlooxTag", 
      "index"
    ], 
    "code_flags": 99, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getXPathAttr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeAttributesString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getCData

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChild

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChildCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "suffix", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXmlNs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setAttribute

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setChild

- Kind: method
- Signature: (self, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ext"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setXmlNs

- Kind: method
- Signature: (self, ns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ns"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery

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

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyQuery", 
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

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyQuery", 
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

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyQuery", 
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

### messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd._NS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BLOCKING_CMD", 
    "CHAT_STATES", 
    "DATA_FORMS", 
    "DELAY", 
    "DISCO_INFO", 
    "DISCO_ITEMS", 
    "MUC_OWNER", 
    "PING", 
    "RESULT_SET_MANAGEMENT", 
    "STANZA_ERROR", 
    "WG_CLIENT", 
    "WG_DISCO_ITEMS", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_ROOMS", 
    "WG_PRIVATE_HISTORY", 
    "WG_SPA_RESOLVER", 
    "WG_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd._TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_LIST", 
    "CREATED_BY", 
    "CRITERION", 
    "DELAY", 
    "ERROR", 
    "FEATURE", 
    "FIELD", 
    "FILTER", 
    "IDENTITY", 
    "ITEM", 
    "LIST", 
    "MESSAGE", 
    "PING", 
    "QUERY", 
    "SET", 
    "UNBLOCK_ITEM", 
    "VALUE", 
    "WG_CLIENT", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_PRIVILEGES", 
    "WG_NICKNAME_PREFIX_SEARCH", 
    "WG_PRIVATE_HISTORY", 
    "X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.blocking_cmd._createBlockItemExt

- Kind: function
- Signature: (jid=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/blocking_cmd.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd._createBlockListExt

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/blocking_cmd.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.blocking_cmd._createUnblockItemExt

- Kind: function
- Signature: (jid=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/blocking_cmd.py", 
    "first_line": 20, 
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

- messenger.proto.xmpp.extensions.blocking_cmd.BlockItemHandler — INHERITS → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.BlockItemQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.BlockListHandler — INHERITS → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.BlockListQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemHandler — INHERITS → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd._NS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd._TAG — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:15Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 40 relationships.
