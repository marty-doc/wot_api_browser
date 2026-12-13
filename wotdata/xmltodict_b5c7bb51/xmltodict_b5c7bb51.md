# xmltodict runtime API

- Module: xmltodict
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:31Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### xmltodict

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AttributesImpl", 
    "OrderedDict", 
    "ParsingInterrupted", 
    "StringIO", 
    "XMLGenerator", 
    "_DictSAXHandler", 
    "_basestring", 
    "_emit", 
    "_process_namespace", 
    "_unicode", 
    "absolute_import", 
    "expat", 
    "lzip", 
    "parse", 
    "unparse"
  ]
}

### xmltodict.AttributesImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "copy", 
    "get", 
    "getLength", 
    "getNameByQName", 
    "getNames", 
    "getQNameByName", 
    "getQNames", 
    "getType", 
    "getValue", 
    "getValueByQName", 
    "has_key", 
    "items", 
    "keys", 
    "values"
  ], 
  "bases": []
}

### xmltodict.AttributesImpl.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getNameByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getQNameByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getQNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getType

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.getValueByQName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.has_key

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.AttributesImpl.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.AttributesImpl"
}

### xmltodict.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### xmltodict.ParsingInterrupted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### xmltodict.StringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### xmltodict.XMLGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_qname", 
    "characters", 
    "endDocument", 
    "endElement", 
    "endElementNS", 
    "endPrefixMapping", 
    "ignorableWhitespace", 
    "processingInstruction", 
    "startDocument", 
    "startElement", 
    "startElementNS", 
    "startPrefixMapping"
  ], 
  "bases": [
    "xml.sax.handler.ContentHandler"
  ]
}

### xmltodict.XMLGenerator._qname

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.characters

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endElement

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.endPrefixMapping

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.ignorableWhitespace

- Kind: method
- Signature: (self, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.processingInstruction

- Kind: method
- Signature: (self, target, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.startDocument

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.startElement

- Kind: method
- Signature: (self, name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict.XMLGenerator.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict.XMLGenerator"
}

### xmltodict._DictSAXHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_attrs_to_dict", 
    "_build_name", 
    "_should_force_list", 
    "characters", 
    "endElement", 
    "push_data", 
    "startElement", 
    "startNamespaceDecl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### xmltodict._DictSAXHandler._attrs_to_dict

- Kind: method
- Signature: (self, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._DictSAXHandler._build_name

- Kind: method
- Signature: (self, full_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._DictSAXHandler._should_force_list

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._DictSAXHandler.characters

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._DictSAXHandler.endElement

- Kind: method
- Signature: (self, full_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._DictSAXHandler.push_data

- Kind: method
- Signature: (self, item, key, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._DictSAXHandler.startElement

- Kind: method
- Signature: (self, full_name, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._DictSAXHandler.startNamespaceDecl

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xmltodict._DictSAXHandler"
}

### xmltodict._basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### xmltodict._emit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xmltodict._process_namespace

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xmltodict._unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### xmltodict.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true
}

### xmltodict.parse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### xmltodict.unparse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.copy (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.get (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getLength (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getNameByQName (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getNames (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getQNameByName (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getQNames (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getType (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getValue (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.getValueByQName (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.has_key (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.items (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.keys (Runtime class dictionary)
- xmltodict.AttributesImpl — DECLARES_METHOD → xmltodict.AttributesImpl.values (Runtime class dictionary)
- xmltodict.OrderedDict — INHERITS → __builtin__.object (Runtime class __bases__)
- xmltodict.ParsingInterrupted — INHERITS → exceptions.Exception (Runtime class __bases__)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator._qname (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.characters (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.endDocument (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.endElement (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.endElementNS (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.endPrefixMapping (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.ignorableWhitespace (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.processingInstruction (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.startDocument (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.startElement (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.startElementNS (Runtime class dictionary)
- xmltodict.XMLGenerator — DECLARES_METHOD → xmltodict.XMLGenerator.startPrefixMapping (Runtime class dictionary)
- xmltodict.XMLGenerator — INHERITS → xml.sax.handler.ContentHandler (Runtime class __bases__)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler._attrs_to_dict (Runtime class dictionary)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler._build_name (Runtime class dictionary)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler._should_force_list (Runtime class dictionary)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler.characters (Runtime class dictionary)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler.endElement (Runtime class dictionary)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler.push_data (Runtime class dictionary)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler.startElement (Runtime class dictionary)
- xmltodict._DictSAXHandler — DECLARES_METHOD → xmltodict._DictSAXHandler.startNamespaceDecl (Runtime class dictionary)
- xmltodict._DictSAXHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- xmltodict._basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- xmltodict._unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- xmltodict — IMPORTS → xml.parsers.expat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:31Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 41 relationships.
