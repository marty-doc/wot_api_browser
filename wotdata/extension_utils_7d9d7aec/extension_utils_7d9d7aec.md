# extension_utils runtime API

- Module: extension_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:40Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### extension_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "LOG_CURRENT_EXCEPTION", 
    "READ_METHOD", 
    "ResMgr", 
    "SoftException", 
    "_CONTENT_TAG", 
    "_INCLUDE_BY_PATH_TAG", 
    "_INCLUDE_TAG", 
    "_MERGE_TAG", 
    "_MergeExtensionFile", 
    "_ROOT_TAG", 
    "_ResMrgMeta", 
    "_XML_NAMESPACE", 
    "absolute_import", 
    "g_extensionsManager", 
    "getRealmFilePath", 
    "importClass", 
    "importlib", 
    "isExtXML", 
    "makeMergeXMLString", 
    "mergeSection", 
    "rmgr", 
    "with_metaclass"
  ]
}

### extension_utils.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### extension_utils.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### extension_utils.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### extension_utils.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.READ_METHOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INCLUDE", 
    "INCLUDE_BY_PATH", 
    "MERGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### extension_utils.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### extension_utils.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.SoftException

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

### extension_utils._CONTENT_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### extension_utils._INCLUDE_BY_PATH_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### extension_utils._INCLUDE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### extension_utils._MERGE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### extension_utils._MergeExtensionFile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_attributeTag", 
    "_closeTag", 
    "_openTag", 
    "makeMergeXMLString", 
    "openSection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### extension_utils._MergeExtensionFile._attributeTag

- Kind: method
- Signature: (cls, tag, attrName, attrValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils._MergeExtensionFile", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "tag", 
      "attrName", 
      "attrValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils._MergeExtensionFile._closeTag

- Kind: method
- Signature: (cls, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils._MergeExtensionFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils._MergeExtensionFile._openTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils._MergeExtensionFile", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tag", 
      "attributes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils._MergeExtensionFile.makeMergeXMLString

- Kind: method
- Signature: (cls, xmlPaths, mergeType, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils._MergeExtensionFile", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "xmlPaths", 
      "mergeType", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils._MergeExtensionFile.openSection

- Kind: method
- Signature: (cls, xmlPath, mergeType, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "extension_utils._MergeExtensionFile", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "xmlPath", 
      "mergeType", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils._ROOT_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### extension_utils._ResMrgMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### extension_utils._XML_NAMESPACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### extension_utils.getRealmFilePath

- Kind: function
- Signature: (filepath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filepath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classPath", 
      "defaultMod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.isExtXML

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_rules.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.makeMergeXMLString

- Kind: function
- Signature: (xmlPaths, mergeType, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlPaths", 
      "mergeType", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.mergeSection

- Kind: function
- Signature: (xmlPath, mergeType, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlPath", 
      "mergeType", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### extension_utils.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- extension_utils.READ_METHOD — INHERITS → __builtin__.object (Runtime class __bases__)
- extension_utils.ResMgr — DECLARES_METHOD → extension_utils.ResMgr.addToCache (Runtime class dictionary)
- extension_utils.ResMgr — DECLARES_METHOD → extension_utils.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- extension_utils.ResMgr — DECLARES_METHOD → extension_utils.ResMgr.isInCache (Runtime class dictionary)
- extension_utils.ResMgr — DECLARES_METHOD → extension_utils.ResMgr.openSection (Runtime class dictionary)
- extension_utils.ResMgr — DECLARES_METHOD → extension_utils.ResMgr.purge (Runtime class dictionary)
- extension_utils.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- extension_utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- extension_utils._MergeExtensionFile — DECLARES_METHOD → extension_utils._MergeExtensionFile._attributeTag (Runtime class dictionary)
- extension_utils._MergeExtensionFile — DECLARES_METHOD → extension_utils._MergeExtensionFile._closeTag (Runtime class dictionary)
- extension_utils._MergeExtensionFile — DECLARES_METHOD → extension_utils._MergeExtensionFile._openTag (Runtime class dictionary)
- extension_utils._MergeExtensionFile — DECLARES_METHOD → extension_utils._MergeExtensionFile.makeMergeXMLString (Runtime class dictionary)
- extension_utils._MergeExtensionFile — DECLARES_METHOD → extension_utils._MergeExtensionFile.openSection (Runtime class dictionary)
- extension_utils._MergeExtensionFile — INHERITS → __builtin__.object (Runtime class __bases__)
- extension_utils._ResMrgMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- extension_utils — IMPORTS → ResMgr (Runtime module namespace reference)
- extension_utils — IMPORTS → importlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:40Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 17 relationships.
