# tutorial.doc_loader runtime API

- Module: tutorial.doc_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:46Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### tutorial.doc_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ChapterParser", 
    "DescriptorParser", 
    "LOG_CURRENT_EXCEPTION", 
    "ResMgr", 
    "absolute_import", 
    "clearChapterData", 
    "gui_config", 
    "loadChapterData", 
    "loadDescriptorData", 
    "parsers", 
    "settings", 
    "sub_parsers"
  ]
}

### tutorial.doc_loader.ChapterParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_parseEntities", 
    "_parseGlobalRuntimeEffects", 
    "_parseScene", 
    "_parseScenes", 
    "_parseSharedScene", 
    "_parseTriggers", 
    "_parseVars", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.ChapterParser._parseEntities

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "flags", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.ChapterParser._parseGlobalRuntimeEffects

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "flags", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.ChapterParser._parseScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "scene", 
      "flags", 
      "itemFlags", 
      "frontEffects"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.ChapterParser._parseScenes

- Kind: method
- Signature: (self, xmlCtx, section, chapter, flags, itemFlags, initial)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "chapter", 
      "flags", 
      "itemFlags", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.ChapterParser._parseSharedScene

- Kind: method
- Signature: (self, chapter, scene, flags, itemFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapter", 
      "scene", 
      "flags", 
      "itemFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.ChapterParser._parseTriggers

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "flags", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.ChapterParser._parseVars

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "flags", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.ChapterParser.parse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.ChapterParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapter", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.DescriptorParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DescriptorParser__parseChapterSummaries", 
    "_getCommonChapterValues", 
    "_parseBonus", 
    "_parseChapter", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.DescriptorParser._DescriptorParser__parseChapterSummaries

- Kind: method
- Signature: (self, xmlCtx, section, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.DescriptorParser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.DescriptorParser._getCommonChapterValues

- Kind: method
- Signature: (self, bonuses, subSection, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.DescriptorParser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonuses", 
      "subSection", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.DescriptorParser._parseBonus

- Kind: method
- Signature: (self, xmlCtx, section, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.DescriptorParser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.DescriptorParser._parseChapter

- Kind: method
- Signature: (self, bonuses, descriptor, subSection, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.DescriptorParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "bonuses", 
      "descriptor", 
      "subSection", 
      "xmlCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.DescriptorParser.parse

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.DescriptorParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.LOG_CURRENT_EXCEPTION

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

### tutorial.doc_loader.clearChapterData

- Kind: function
- Signature: (chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/__init__.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.loadChapterData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "chapter", 
      "chapterParser", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/doc_loader/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.loadDescriptorData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "setting", 
      "exParsers", 
      "clearCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/tutorial/doc_loader/__init__.py", 
    "first_line": 17, 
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

- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser._parseEntities (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser._parseGlobalRuntimeEffects (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser._parseScene (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser._parseScenes (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser._parseSharedScene (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser._parseTriggers (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser._parseVars (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.ChapterParser.parse (Runtime class dictionary)
- tutorial.doc_loader.ChapterParser — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.DescriptorParser._DescriptorParser__parseChapterSummaries (Runtime class dictionary)
- tutorial.doc_loader.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.DescriptorParser._getCommonChapterValues (Runtime class dictionary)
- tutorial.doc_loader.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.DescriptorParser._parseBonus (Runtime class dictionary)
- tutorial.doc_loader.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.DescriptorParser._parseChapter (Runtime class dictionary)
- tutorial.doc_loader.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.DescriptorParser.parse (Runtime class dictionary)
- tutorial.doc_loader.DescriptorParser — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader — IMPORTS → ResMgr (Runtime module namespace reference)
- tutorial.doc_loader — IMPORTS → tutorial.doc_loader.gui_config (Runtime module namespace reference)
- tutorial.doc_loader — IMPORTS → tutorial.doc_loader.parsers (Runtime module namespace reference)
- tutorial.doc_loader — IMPORTS → tutorial.doc_loader.sub_parsers (Runtime module namespace reference)
- tutorial.doc_loader — IMPORTS → tutorial.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:46Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
