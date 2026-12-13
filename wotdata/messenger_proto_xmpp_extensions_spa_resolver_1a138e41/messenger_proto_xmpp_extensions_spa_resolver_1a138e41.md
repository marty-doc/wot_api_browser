# messenger.proto.xmpp.extensions.spa_resolver runtime API

- Module: messenger.proto.xmpp.extensions.spa_resolver
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:32Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.spa_resolver

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "IQChildHandler", 
    "IQ_TYPE", 
    "PyExtension", 
    "PyQuery", 
    "SpaResolverByIDsQuery", 
    "SpaResolverError", 
    "SpaResolverHandler", 
    "SpaResolverItem", 
    "SpaResolverQuery", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "long"
  ]
}

### messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_index", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler"
}

### messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler"
}

### messenger.proto.xmpp.extensions.spa_resolver.IQ_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension._addChildToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension._addSuffixToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension._getChildData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension._getChildTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension._getXPathAttr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension._makeAttributesString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getCData

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getChild

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getChildCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getXmlNs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.setAttribute

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.setChild

- Kind: method
- Signature: (self, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyExtension.setXmlNs

- Kind: method
- Signature: (self, ns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyExtension"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### messenger.proto.xmpp.extensions.spa_resolver.PyQuery.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyQuery"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyQuery.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyQuery"
}

### messenger.proto.xmpp.extensions.spa_resolver.PyQuery.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.PyQuery"
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverByIDsQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError"
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError"
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError"
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
  ]
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem"
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem"
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDefaultData"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.spa_resolver.SpaResolverQuery.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.spa_resolver.SpaResolverQuery"
}

### messenger.proto.xmpp.extensions.spa_resolver._NS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### messenger.proto.xmpp.extensions.spa_resolver._TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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

### messenger.proto.xmpp.extensions.spa_resolver.long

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
  "attribute_count": 57, 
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

- messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.IQChildHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.PyQuery — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverByIDsQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverError — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverHandler — INHERITS → messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverItem — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.spa_resolver.SpaResolverQuery.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.spa_resolver.SpaResolverQuery — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver._NS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver._TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.spa_resolver.long — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:32Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 43 relationships.
