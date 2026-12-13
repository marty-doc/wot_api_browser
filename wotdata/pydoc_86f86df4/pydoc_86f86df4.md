# pydoc runtime API

- Module: pydoc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:30Z
- Symbols: 149
- Resources: 0

## Runtime symbols

### pydoc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "Doc", 
    "ErrorDuringImport", 
    "HTMLDoc", 
    "HTMLRepr", 
    "Helper", 
    "ModuleScanner", 
    "Repr", 
    "Scanner", 
    "TextDoc", 
    "TextRepr", 
    "_OLD_INSTANCE_TYPE", 
    "_OldStyleClass", 
    "_binstr", 
    "_encode", 
    "_encoding", 
    "_is_some_method", 
    "_re_stripid", 
    "_split_list", 
    "_unicode", 
    "allmethods", 
    "apropos", 
    "classify_class_attrs", 
    "classname", 
    "cli", 
    "cram", 
    "deque", 
    "describe", 
    "doc", 
    "expandtabs", 
    "extract_tb", 
    "find", 
    "getdoc", 
    "getpager", 
    "gui", 
    "help", 
    "html", 
    "imp", 
    "importfile", 
    "inspect", 
    "isdata", 
    "ispackage", 
    "ispath", 
    "join", 
    "locale", 
    "locate", 
    "lower", 
    "os", 
    "pager", 
    "pathdirs", 
    "pipepager", 
    "pkgutil", 
    "plain", 
    "plainpager", 
    "re", 
    "render_doc", 
    "replace", 
    "resolve", 
    "rfind", 
    "rstrip", 
    "safeimport", 
    "serve", 
    "source_synopsis", 
    "split", 
    "splitdoc", 
    "strip", 
    "stripid", 
    "synopsis", 
    "sys", 
    "tempfilepager", 
    "text", 
    "ttypager", 
    "types", 
    "visiblename", 
    "warnings", 
    "writedoc", 
    "writedocs"
  ]
}

### pydoc.Doc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "docclass", 
    "docdata", 
    "docmodule", 
    "docother", 
    "docproperty", 
    "docroutine", 
    "document", 
    "fail", 
    "getdocloc"
  ], 
  "bases": []
}

### pydoc.Doc.docclass

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docdata

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docmodule

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docother

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docproperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.docroutine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.document

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.fail

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.Doc.getdocloc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Doc"
}

### pydoc.ErrorDuringImport

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### pydoc.HTMLDoc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_docdescriptor", 
    "_repr_instance", 
    "bigsection", 
    "classlink", 
    "docclass", 
    "docdata", 
    "docmodule", 
    "docother", 
    "docproperty", 
    "docroutine", 
    "escape", 
    "formattree", 
    "formatvalue", 
    "grey", 
    "heading", 
    "index", 
    "markup", 
    "modpkglink", 
    "modulelink", 
    "multicolumn", 
    "namelink", 
    "page", 
    "preformat", 
    "repr", 
    "section"
  ], 
  "bases": [
    "pydoc.Doc"
  ]
}

### pydoc.HTMLDoc._docdescriptor

- Kind: method
- Signature: (self, name, value, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.bigsection

- Kind: method
- Signature: (self, title, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.classlink

- Kind: method
- Signature: (self, object, modname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docclass

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docdata

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docmodule

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docother

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docproperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.docroutine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.escape

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.formattree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.formatvalue

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.grey

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.heading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.markup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.modpkglink

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.modulelink

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.multicolumn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.namelink

- Kind: method
- Signature: (self, name, *dicts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.page

- Kind: method
- Signature: (self, title, contents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.preformat

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.repr

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLDoc.section

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLDoc"
}

### pydoc.HTMLRepr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "escape", 
    "repr", 
    "repr1", 
    "repr_instance", 
    "repr_str", 
    "repr_string", 
    "repr_unicode"
  ], 
  "bases": [
    "repr.Repr"
  ]
}

### pydoc.HTMLRepr.escape

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr1

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_instance

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_str

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_string

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.HTMLRepr.repr_unicode

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.HTMLRepr"
}

### pydoc.Helper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_GoInteractive", 
    "_strprefixes", 
    "_symbols_inverse", 
    "getline", 
    "help", 
    "input", 
    "interact", 
    "intro", 
    "keywords", 
    "list", 
    "listkeywords", 
    "listmodules", 
    "listsymbols", 
    "listtopics", 
    "output", 
    "showsymbol", 
    "showtopic", 
    "symbol", 
    "symbols", 
    "symbols_", 
    "topic", 
    "topics"
  ], 
  "bases": []
}

### pydoc.Helper.getline

- Kind: method
- Signature: (self, prompt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.help

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.input

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.interact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.intro

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listkeywords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listmodules

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listsymbols

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.listtopics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.output

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.showsymbol

- Kind: method
- Signature: (self, symbol)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.Helper.showtopic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Helper"
}

### pydoc.ModuleScanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "run"
  ], 
  "bases": []
}

### pydoc.ModuleScanner.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.ModuleScanner"
}

### pydoc.Repr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_repr_iterable", 
    "repr", 
    "repr1", 
    "repr_array", 
    "repr_deque", 
    "repr_dict", 
    "repr_frozenset", 
    "repr_instance", 
    "repr_list", 
    "repr_long", 
    "repr_set", 
    "repr_str", 
    "repr_tuple"
  ], 
  "bases": []
}

### pydoc.Repr._repr_iterable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr1

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_array

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_deque

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_dict

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_frozenset

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_instance

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_list

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_long

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_set

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_str

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Repr.repr_tuple

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Repr"
}

### pydoc.Scanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "next"
  ], 
  "bases": []
}

### pydoc.Scanner.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.Scanner"
}

### pydoc.TextDoc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_docdescriptor", 
    "_repr_instance", 
    "bold", 
    "docclass", 
    "docdata", 
    "docmodule", 
    "docother", 
    "docproperty", 
    "docroutine", 
    "formattree", 
    "formatvalue", 
    "indent", 
    "repr", 
    "section"
  ], 
  "bases": [
    "pydoc.Doc"
  ]
}

### pydoc.TextDoc._docdescriptor

- Kind: method
- Signature: (self, name, value, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.bold

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.docclass

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.docdata

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.docmodule

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.docother

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.docproperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.docroutine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.formattree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.formatvalue

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.indent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.repr

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextDoc.section

- Kind: method
- Signature: (self, title, contents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextDoc"
}

### pydoc.TextRepr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "repr1", 
    "repr_instance", 
    "repr_str", 
    "repr_string"
  ], 
  "bases": [
    "repr.Repr"
  ]
}

### pydoc.TextRepr.repr1

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextRepr"
}

### pydoc.TextRepr.repr_instance

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextRepr"
}

### pydoc.TextRepr.repr_str

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextRepr"
}

### pydoc.TextRepr.repr_string

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pydoc.TextRepr"
}

### pydoc._OLD_INSTANCE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instance(class[, dict])

Create an instance without calling its __init__() method.
The class must be a classic class.
If present, dict must be a dictionary or None.

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pydoc._OldStyleClass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": []
}

### pydoc._binstr

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc._encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc._encoding

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pydoc._is_some_method

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc._split_list

- Kind: function
- Signature: (s, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc._unicode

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

### pydoc.allmethods

- Kind: function
- Signature: (cl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.apropos

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.classify_class_attrs

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.classname

- Kind: function
- Signature: (object, modname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.cli

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.cram

- Kind: function
- Signature: (text, maxlen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pydoc.describe

- Kind: function
- Signature: (thing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.doc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.expandtabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.extract_tb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.find

- Kind: function
- Signature: (s, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.getdoc

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.getpager

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.gui

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.importfile

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.isdata

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.ispackage

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.ispath

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.join

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.locate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.lower

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.pager

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.pathdirs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.pipepager

- Kind: function
- Signature: (text, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.plain

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.plainpager

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.render_doc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.replace

- Kind: function
- Signature: (text, *pairs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.resolve

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.rfind

- Kind: function
- Signature: (s, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.rstrip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.safeimport

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.serve

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.source_synopsis

- Kind: function
- Signature: (file)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.split

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.splitdoc

- Kind: function
- Signature: (doc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.strip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.stripid

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.synopsis

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.tempfilepager

- Kind: function
- Signature: (text, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.ttypager

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.visiblename

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.writedoc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pydoc.writedocs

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

- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.docclass (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.docdata (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.docmodule (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.docother (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.docproperty (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.docroutine (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.document (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.fail (Runtime class dictionary)
- pydoc.Doc — DECLARES_METHOD → pydoc.Doc.getdocloc (Runtime class dictionary)
- pydoc.ErrorDuringImport — INHERITS → exceptions.Exception (Runtime class __bases__)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc._docdescriptor (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.bigsection (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.classlink (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.docclass (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.docdata (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.docmodule (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.docother (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.docproperty (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.docroutine (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.escape (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.formattree (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.formatvalue (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.grey (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.heading (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.index (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.markup (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.modpkglink (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.modulelink (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.multicolumn (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.namelink (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.page (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.preformat (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.repr (Runtime class dictionary)
- pydoc.HTMLDoc — DECLARES_METHOD → pydoc.HTMLDoc.section (Runtime class dictionary)
- pydoc.HTMLDoc — INHERITS → pydoc.Doc (Runtime class __bases__)
- pydoc.HTMLRepr — DECLARES_METHOD → pydoc.HTMLRepr.escape (Runtime class dictionary)
- pydoc.HTMLRepr — DECLARES_METHOD → pydoc.HTMLRepr.repr (Runtime class dictionary)
- pydoc.HTMLRepr — DECLARES_METHOD → pydoc.HTMLRepr.repr1 (Runtime class dictionary)
- pydoc.HTMLRepr — DECLARES_METHOD → pydoc.HTMLRepr.repr_instance (Runtime class dictionary)
- pydoc.HTMLRepr — DECLARES_METHOD → pydoc.HTMLRepr.repr_str (Runtime class dictionary)
- pydoc.HTMLRepr — DECLARES_METHOD → pydoc.HTMLRepr.repr_string (Runtime class dictionary)
- pydoc.HTMLRepr — DECLARES_METHOD → pydoc.HTMLRepr.repr_unicode (Runtime class dictionary)
- pydoc.HTMLRepr — INHERITS → repr.Repr (Runtime class __bases__)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.getline (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.help (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.interact (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.intro (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.list (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.listkeywords (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.listmodules (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.listsymbols (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.listtopics (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.showsymbol (Runtime class dictionary)
- pydoc.Helper — DECLARES_METHOD → pydoc.Helper.showtopic (Runtime class dictionary)
- pydoc.Helper — DECLARES_PROPERTY → pydoc.Helper.input (Runtime property descriptor)
- pydoc.Helper — DECLARES_PROPERTY → pydoc.Helper.output (Runtime property descriptor)
- pydoc.ModuleScanner — DECLARES_METHOD → pydoc.ModuleScanner.run (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr._repr_iterable (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr1 (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_array (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_deque (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_dict (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_frozenset (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_instance (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_list (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_long (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_set (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_str (Runtime class dictionary)
- pydoc.Repr — DECLARES_METHOD → pydoc.Repr.repr_tuple (Runtime class dictionary)
- pydoc.Scanner — DECLARES_METHOD → pydoc.Scanner.next (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc._docdescriptor (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.bold (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.docclass (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.docdata (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.docmodule (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.docother (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.docproperty (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.docroutine (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.formattree (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.formatvalue (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.indent (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.repr (Runtime class dictionary)
- pydoc.TextDoc — DECLARES_METHOD → pydoc.TextDoc.section (Runtime class dictionary)
- pydoc.TextDoc — INHERITS → pydoc.Doc (Runtime class __bases__)
- pydoc.TextRepr — DECLARES_METHOD → pydoc.TextRepr.repr1 (Runtime class dictionary)
- pydoc.TextRepr — DECLARES_METHOD → pydoc.TextRepr.repr_instance (Runtime class dictionary)
- pydoc.TextRepr — DECLARES_METHOD → pydoc.TextRepr.repr_str (Runtime class dictionary)
- pydoc.TextRepr — DECLARES_METHOD → pydoc.TextRepr.repr_string (Runtime class dictionary)
- pydoc.TextRepr — INHERITS → repr.Repr (Runtime class __bases__)
- pydoc._OLD_INSTANCE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- pydoc._unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- pydoc.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- pydoc — IMPORTS → imp (Runtime module namespace reference)
- pydoc — IMPORTS → inspect (Runtime module namespace reference)
- pydoc — IMPORTS → locale (Runtime module namespace reference)
- pydoc — IMPORTS → os (Runtime module namespace reference)
- pydoc — IMPORTS → pkgutil (Runtime module namespace reference)
- pydoc — IMPORTS → re (Runtime module namespace reference)
- pydoc — IMPORTS → sys (Runtime module namespace reference)
- pydoc — IMPORTS → types (Runtime module namespace reference)
- pydoc — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:30Z | runtime_introspection | Read-only REPL inventory: 149 symbols and 102 relationships.
