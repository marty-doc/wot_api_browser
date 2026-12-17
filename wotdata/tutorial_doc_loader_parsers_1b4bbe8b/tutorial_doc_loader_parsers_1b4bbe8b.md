# tutorial.doc_loader.parsers runtime API

- Module: tutorial.doc_loader.parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:46Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### tutorial.doc_loader.parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BONUSES_REFS_FILE_PATH", 
    "BonusRefParser", 
    "Chapter", 
    "ChapterParser", 
    "DescriptorData", 
    "DescriptorParser", 
    "HintsData", 
    "HintsParser", 
    "ResMgr", 
    "Scene", 
    "_xml", 
    "absolute_import", 
    "sub_parsers"
  ]
}

### tutorial.doc_loader.parsers.BONUSES_REFS_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.doc_loader.parsers.BonusRefParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.parsers.BonusRefParser.parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.BonusRefParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_Chapter__getEffectsList", 
    "addGlobalEffect", 
    "addHasIDEntity", 
    "addScene", 
    "addTrigger", 
    "addVarSet", 
    "clear", 
    "getBonus", 
    "getBonusID", 
    "getBonusMessage", 
    "getFilePath", 
    "getFlags", 
    "getGlobalEffects", 
    "getHasIDEntity", 
    "getInitialScene", 
    "getScene", 
    "getSharedScenePath", 
    "getTrigger", 
    "getVarSets", 
    "hasBonus", 
    "ignoreBonus", 
    "isBonusReceived", 
    "isInScene", 
    "isValid", 
    "setDefaultSceneID", 
    "setFlags", 
    "setInitialSceneID", 
    "setValid"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.doc_loader.parsers.Chapter._Chapter__getEffectsList

- Kind: method
- Signature: (self, isPostScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPostScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.addGlobalEffect

- Kind: method
- Signature: (self, effect, isPostScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effect", 
      "isPostScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.addHasIDEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.addScene

- Kind: method
- Signature: (self, scene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.addTrigger

- Kind: method
- Signature: (self, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "trigger"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.addVarSet

- Kind: method
- Signature: (self, varSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "varSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getBonusID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getBonusMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getFilePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getGlobalEffects

- Kind: method
- Signature: (self, isPostScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPostScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getHasIDEntity

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getInitialScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getSharedScenePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getTrigger

- Kind: method
- Signature: (self, triggerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.getVarSets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.hasBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.ignoreBonus

- Kind: method
- Signature: (self, bonusCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.isBonusReceived

- Kind: method
- Signature: (self, bonusCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.isInScene

- Kind: method
- Signature: (self, scene, nextSceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scene", 
      "nextSceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.setDefaultSceneID

- Kind: method
- Signature: (self, defaultSceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultSceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.setFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.setInitialSceneID

- Kind: method
- Signature: (self, initialSceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialSceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Chapter.setValid

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Chapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.ChapterParser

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

### tutorial.doc_loader.parsers.ChapterParser._parseEntities

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.ChapterParser._parseGlobalRuntimeEffects

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.ChapterParser._parseScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.ChapterParser._parseScenes

- Kind: method
- Signature: (self, xmlCtx, section, chapter, flags, itemFlags, initial)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.ChapterParser._parseSharedScene

- Kind: method
- Signature: (self, chapter, scene, flags, itemFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.ChapterParser._parseTriggers

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.ChapterParser._parseVars

- Kind: method
- Signature: (self, xmlCtx, section, flags, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.ChapterParser.parse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser", 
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

### tutorial.doc_loader.parsers.DescriptorData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addChapter", 
    "getChapter", 
    "getGuiFilePath", 
    "getInitialChapterID", 
    "getNextChapterID", 
    "isChapterInitial", 
    "setGuiFilePath", 
    "setInitialChapterID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.parsers.DescriptorData.addChapter

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorData.getChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorData.getGuiFilePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorData.getInitialChapterID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completed"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorData.getNextChapterID

- Kind: method
- Signature: (self, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorData.isChapterInitial

- Kind: method
- Signature: (self, chapter, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapter", 
      "completed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorData.setGuiFilePath

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorData.setInitialChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/descriptor.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.DescriptorParser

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

### tutorial.doc_loader.parsers.DescriptorParser._DescriptorParser__parseChapterSummaries

- Kind: method
- Signature: (self, xmlCtx, section, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser", 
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

### tutorial.doc_loader.parsers.DescriptorParser._getCommonChapterValues

- Kind: method
- Signature: (self, bonuses, subSection, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser", 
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

### tutorial.doc_loader.parsers.DescriptorParser._parseBonus

- Kind: method
- Signature: (self, xmlCtx, section, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser", 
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

### tutorial.doc_loader.parsers.DescriptorParser._parseChapter

- Kind: method
- Signature: (self, bonuses, descriptor, subSection, xmlCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser", 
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

### tutorial.doc_loader.parsers.DescriptorParser.parse

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser", 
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

### tutorial.doc_loader.parsers.HintsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_delHints", 
    "addHint", 
    "getGuiFilePath", 
    "getHints", 
    "getHintsCount", 
    "hintsForItem", 
    "markAsShown", 
    "markHintsAsShown", 
    "setGuiFilePath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.parsers.HintsData._delHints

- Kind: method
- Signature: (hintsList, ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "hintsList", 
      "ids"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.addHint

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.getGuiFilePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.getHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.getHintsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.hintsForItem

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.markAsShown

- Kind: method
- Signature: (self, itemID, hintID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "hintID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.markHintsAsShown

- Kind: method
- Signature: (self, hintIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hintIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsData.setGuiFilePath

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/hints.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.HintsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.doc_loader.parsers.HintsParser.parse

- Kind: method
- Signature: (filePath, excludedHints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.HintsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "excludedHints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/doc_loader/parsers/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addEffect", 
    "addGuiItem", 
    "addPostEffect", 
    "clear", 
    "getEffects", 
    "getGuiItem", 
    "getGuiItems", 
    "getPostEffects"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.doc_loader.parsers.Scene.addEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effect", 
      "front"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene.addGuiItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene.addPostEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "postEffect", 
      "front"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene.getEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene.getGuiItem

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene.getGuiItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.doc_loader.parsers.Scene.getPostEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.doc_loader.parsers.Scene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/chapter.py", 
    "first_line": 298, 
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

- tutorial.doc_loader.parsers.BonusRefParser — DECLARES_METHOD → tutorial.doc_loader.parsers.BonusRefParser.parse (Runtime class dictionary)
- tutorial.doc_loader.parsers.BonusRefParser — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser._parseEntities (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser._parseGlobalRuntimeEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser._parseScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser._parseScenes (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser._parseSharedScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser._parseTriggers (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser._parseVars (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — DECLARES_METHOD → tutorial.doc_loader.parsers.ChapterParser.parse (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter._Chapter__getEffectsList (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.addGlobalEffect (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.addHasIDEntity (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.addScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.addTrigger (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.addVarSet (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.clear (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getBonusID (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getBonusMessage (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getFlags (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getGlobalEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getHasIDEntity (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getInitialScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getSharedScenePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getTrigger (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.getVarSets (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.hasBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.ignoreBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.isBonusReceived (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.isInScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.isValid (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.setDefaultSceneID (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.setFlags (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.setInitialSceneID (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — DECLARES_METHOD → tutorial.doc_loader.parsers.Chapter.setValid (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.addChapter (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.getChapter (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.getGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.getInitialChapterID (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.getNextChapterID (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.isChapterInitial (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.setGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorData.setInitialChapterID (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorParser._DescriptorParser__parseChapterSummaries (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorParser._getCommonChapterValues (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorParser._parseBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorParser._parseChapter (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser — DECLARES_METHOD → tutorial.doc_loader.parsers.DescriptorParser.parse (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData._delHints (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.addHint (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.getGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.getHints (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.getHintsCount (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.hintsForItem (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.markAsShown (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.markHintsAsShown (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsData.setGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.HintsParser — DECLARES_METHOD → tutorial.doc_loader.parsers.HintsParser.parse (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsParser — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.addEffect (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.addGuiItem (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.addPostEffect (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.clear (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.getEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.getGuiItem (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.getGuiItems (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — DECLARES_METHOD → tutorial.doc_loader.parsers.Scene.getPostEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene — INHERITS → tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.doc_loader.parsers — IMPORTS → ResMgr (Runtime module namespace reference)
- tutorial.doc_loader.parsers — IMPORTS → items._xml (Runtime module namespace reference)
- tutorial.doc_loader.parsers — IMPORTS → tutorial.doc_loader.sub_parsers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:46Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 79 relationships.
