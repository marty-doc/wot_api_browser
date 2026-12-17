# messenger.proto.xmpp.extensions.contact_note runtime API

- Module: messenger.proto.xmpp.extensions.contact_note
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:18Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.contact_note

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "IQHandler", 
    "IQ_TYPE", 
    "NoteID", 
    "NoteItem", 
    "NoteList", 
    "NoteQuery", 
    "NoteText", 
    "NotesListHandler", 
    "NotesListQuery", 
    "PyExtension", 
    "PyQuery", 
    "RemoveNoteQuery", 
    "RemoveNotesQuery", 
    "ResultSet", 
    "RqResultSet", 
    "SetNoteQuery", 
    "SetNotesQuery", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "basestring", 
    "html", 
    "long"
  ]
}

### messenger.proto.xmpp.extensions.contact_note.IQHandler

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

### messenger.proto.xmpp.extensions.contact_note.IQHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.IQHandler", 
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

### messenger.proto.xmpp.extensions.contact_note.IQ_TYPE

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

### messenger.proto.xmpp.extensions.contact_note.NoteID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dbID", 
    "_makeChildrenString", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.contact_note.NoteID._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteID.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteID.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteItem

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

### messenger.proto.xmpp.extensions.contact_note.NoteItem.getDefaultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteItem.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getXPathAttr", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.contact_note.NoteList._getXPathAttr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteList.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteList.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteQuery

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

### messenger.proto.xmpp.extensions.contact_note.NoteQuery.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteQuery", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteQuery.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteQuery", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteText

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeChildrenString", 
    "_text", 
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.contact_note.NoteText._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteText.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteText.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NoteText.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/contact_note.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.NotesListHandler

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

### messenger.proto.xmpp.extensions.contact_note.NotesListQuery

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

### messenger.proto.xmpp.extensions.contact_note.PyExtension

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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._addChildToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._addSuffixToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._getXPathAttr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._makeAttributesString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getCData

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getChild

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getChildCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getXmlNs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.setAttribute

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.setChild

- Kind: method
- Signature: (self, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyExtension.setXmlNs

- Kind: method
- Signature: (self, ns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension", 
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

### messenger.proto.xmpp.extensions.contact_note.PyQuery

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

### messenger.proto.xmpp.extensions.contact_note.PyQuery.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyQuery", 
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

### messenger.proto.xmpp.extensions.contact_note.PyQuery.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyQuery", 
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

### messenger.proto.xmpp.extensions.contact_note.PyQuery.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyQuery", 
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

### messenger.proto.xmpp.extensions.contact_note.RemoveNoteQuery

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

### messenger.proto.xmpp.extensions.contact_note.RemoveNotesQuery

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

### messenger.proto.xmpp.extensions.contact_note.ResultSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_converter", 
    "clear", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.contact_note.ResultSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.ResultSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/rsm.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.ResultSet.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.ResultSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/rsm.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.ResultSet.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.ResultSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/rsm.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.RqResultSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.rsm.ResultSet"
  ]
}

### messenger.proto.xmpp.extensions.contact_note.RqResultSet.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.RqResultSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/rsm.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.extensions.contact_note.SetNoteQuery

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

### messenger.proto.xmpp.extensions.contact_note.SetNotesQuery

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

### messenger.proto.xmpp.extensions.contact_note._NS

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

### messenger.proto.xmpp.extensions.contact_note._TAG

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

### messenger.proto.xmpp.extensions.contact_note.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.contact_note.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.extensions.contact_note.IQHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.IQHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteID — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteID._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteID — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteID.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteID — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteID.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteID — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteItem — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteItem.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteItem — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteItem.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteItem — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteList — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteList._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteList — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteList.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteList — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteList.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteList — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteQuery.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteQuery.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteQuery — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteText — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteText._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteText.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteText.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.NoteText.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NotesListHandler — INHERITS → messenger.proto.xmpp.extensions.shared_handlers.IQHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NotesListQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyQuery — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.RemoveNoteQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.RemoveNotesQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.ResultSet — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.ResultSet.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.ResultSet — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.ResultSet.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.ResultSet — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.ResultSet.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.ResultSet — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.RqResultSet — DECLARES_METHOD → messenger.proto.xmpp.extensions.contact_note.RqResultSet.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.RqResultSet — INHERITS → messenger.proto.xmpp.extensions.rsm.ResultSet (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.SetNoteQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.SetNotesQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note._NS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note._TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.long — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note — IMPORTS → helpers.html (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:18Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 64 relationships.
