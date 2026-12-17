# messenger.proto.xmpp.extensions.disco runtime API

- Module: messenger.proto.xmpp.extensions.disco
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:20Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.disco

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CreatedByElement", 
    "DiscoInfoExtension", 
    "DiscoInfoHandler", 
    "DiscoInfoQuery", 
    "FeatureElement", 
    "IQHandler", 
    "IQ_TYPE", 
    "Identity", 
    "IdentityElement", 
    "PyExtension", 
    "PyQuery", 
    "WgSharedExtension", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "namedtuple"
  ]
}

### messenger.proto.xmpp.extensions.disco.CreatedByElement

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

### messenger.proto.xmpp.extensions.disco.CreatedByElement.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.CreatedByElement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.CreatedByElement.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.CreatedByElement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeChildrenString", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.DiscoInfoExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.DiscoInfoExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.DiscoInfoExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.DiscoInfoHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQHandler"
  ]
}

### messenger.proto.xmpp.extensions.disco.DiscoInfoQuery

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

### messenger.proto.xmpp.extensions.disco.FeatureElement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDefaultData"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.disco.FeatureElement.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.FeatureElement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.IQHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.disco.IQHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.IQHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.IQ_TYPE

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

### messenger.proto.xmpp.extensions.disco.Identity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Identity(name, category, type)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "category", 
    "name", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.xmpp.extensions.disco.Identity._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.Identity._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Identity object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.Identity._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Identity object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.extensions.disco.Identity.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

### messenger.proto.xmpp.extensions.disco.Identity.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

### messenger.proto.xmpp.extensions.disco.Identity.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

### messenger.proto.xmpp.extensions.disco.IdentityElement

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

### messenger.proto.xmpp.extensions.disco.IdentityElement.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.IdentityElement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.IdentityElement.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.IdentityElement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/disco.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.PyExtension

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

### messenger.proto.xmpp.extensions.disco.PyExtension._addChildToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension._addSuffixToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension._getChildData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension._getChildTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension._getXPathAttr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension._makeAttributesString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getCData

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getChild

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getChildCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.getXmlNs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.setAttribute

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.setChild

- Kind: method
- Signature: (self, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyExtension.setXmlNs

- Kind: method
- Signature: (self, ns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension", 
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

### messenger.proto.xmpp.extensions.disco.PyQuery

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

### messenger.proto.xmpp.extensions.disco.PyQuery.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyQuery", 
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

### messenger.proto.xmpp.extensions.disco.PyQuery.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyQuery", 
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

### messenger.proto.xmpp.extensions.disco.PyQuery.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyQuery", 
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

### messenger.proto.xmpp.extensions.disco.WgSharedExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.disco.WgSharedExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.WgSharedExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.WgSharedExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.WgSharedExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco.WgSharedExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.disco.WgSharedExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.disco._NS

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

### messenger.proto.xmpp.extensions.disco._TAG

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

### messenger.proto.xmpp.extensions.disco.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.extensions.disco.CreatedByElement — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.CreatedByElement.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.CreatedByElement — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.CreatedByElement.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.CreatedByElement — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.DiscoInfoExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.DiscoInfoHandler — INHERITS → messenger.proto.xmpp.extensions.shared_handlers.IQHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.DiscoInfoQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.FeatureElement — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.FeatureElement.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.FeatureElement — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.IQHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.IQHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.IdentityElement — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.IdentityElement.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.IdentityElement — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.IdentityElement.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.IdentityElement — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.Identity — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.Identity._asdict (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.Identity — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.Identity._make (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.Identity — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.Identity._replace (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.Identity — DECLARES_PROPERTY → messenger.proto.xmpp.extensions.disco.Identity.category (Runtime property descriptor)
- messenger.proto.xmpp.extensions.disco.Identity — DECLARES_PROPERTY → messenger.proto.xmpp.extensions.disco.Identity.name (Runtime property descriptor)
- messenger.proto.xmpp.extensions.disco.Identity — DECLARES_PROPERTY → messenger.proto.xmpp.extensions.disco.Identity.type (Runtime property descriptor)
- messenger.proto.xmpp.extensions.disco.Identity — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyQuery — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.WgSharedExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.WgSharedExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.disco.WgSharedExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco._NS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco._TAG — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:20Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 55 relationships.
