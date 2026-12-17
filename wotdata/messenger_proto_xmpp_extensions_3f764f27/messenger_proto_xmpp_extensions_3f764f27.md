# messenger.proto.xmpp.extensions runtime API

- Module: messenger.proto.xmpp.extensions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:14Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PyExtension", 
    "PyHandler", 
    "PyQuery", 
    "SimpleExtension", 
    "_XML_NAMESPACE_ATTR", 
    "blocking_cmd", 
    "chat", 
    "contact_item", 
    "contact_note", 
    "dataform", 
    "disco", 
    "error", 
    "ext_constants", 
    "ping", 
    "rsm", 
    "shared_handlers", 
    "shared_queries", 
    "spa_resolver", 
    "wg_items"
  ]
}

### messenger.proto.xmpp.extensions.PyExtension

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

### messenger.proto.xmpp.extensions.PyExtension._addChildToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension._addSuffixToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension._getChildData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension._getChildTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension._getXPathAttr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension._makeAttributesString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getCData

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getChild

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getChildCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.getXmlNs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.setAttribute

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.setChild

- Kind: method
- Signature: (self, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyExtension.setXmlNs

- Kind: method
- Signature: (self, ns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyExtension", 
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

### messenger.proto.xmpp.extensions.PyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ext", 
    "clear", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.PyHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.PyHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.PyHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.PyQuery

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

### messenger.proto.xmpp.extensions.PyQuery.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyQuery", 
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

### messenger.proto.xmpp.extensions.PyQuery.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyQuery", 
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

### messenger.proto.xmpp.extensions.PyQuery.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.PyQuery", 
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

### messenger.proto.xmpp.extensions.SimpleExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeChildrenString", 
    "_value"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.SimpleExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.SimpleExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions._XML_NAMESPACE_ATTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.PyQuery — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.SimpleExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.SimpleExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.SimpleExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.blocking_cmd (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.contact_item (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.contact_note (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.dataform (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.disco (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.error (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.ext_constants (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.ping (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.rsm (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.shared_handlers (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.shared_queries (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.spa_resolver (Runtime module namespace reference)
- messenger.proto.xmpp.extensions — IMPORTS → messenger.proto.xmpp.extensions.wg_items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:14Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 45 relationships.
