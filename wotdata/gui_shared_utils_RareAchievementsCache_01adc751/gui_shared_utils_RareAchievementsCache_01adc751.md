# gui.shared.utils.RareAchievementsCache runtime API

- Module: gui.shared.utils.RareAchievementsCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:21Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### gui.shared.utils.RareAchievementsCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Event", 
    "IMAGE_PATH", 
    "IMAGE_TYPE", 
    "IRaresCache", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "RaresCache", 
    "ResMgr", 
    "URL_NAMES", 
    "absolute_import", 
    "getClientLanguage", 
    "getRareAchievementImage", 
    "getRareAchievementImageBig", 
    "getRareAchievementImageUrl", 
    "getRareAchievementText", 
    "i18n", 
    "lfilter", 
    "partial", 
    "re"
  ]
}

### gui.shared.utils.RareAchievementsCache.IMAGE_PATH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IT_180X180", 
    "IT_67X71"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.RareAchievementsCache.IMAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IT_180X180", 
    "IT_67X71"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.RareAchievementsCache.IRaresCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.getAchievementImageUrl

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.IRaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listOfIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.LOG_CURRENT_EXCEPTION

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

### gui.shared.utils.RareAchievementsCache.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.RareAchievementsCache.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "RARE_ACHIEVEMENT_ICON_PATTERN", 
    "RARE_ACHIEVEMENT_PATTERN", 
    "RARE_ACHIEVEMENT_PREFIX", 
    "_RaresCache__getRareAchievementID", 
    "_RaresCache__onImageReceived", 
    "_RaresCache__onTextReceived", 
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "request"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.IRaresCache"
  ]
}

### gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__getRareAchievementID

- Kind: method
- Signature: (cls, rareName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rareName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onImageReceived

- Kind: method
- Signature: (self, imgType, imgID, imageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "imgType", 
      "imgID", 
      "imageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onTextReceived

- Kind: method
- Signature: (self, rareID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rareID", 
      "text"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.getAchievementImageUrl

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.RaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listOfIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/RareAchievementsCache.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.getClientLanguage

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.getRareAchievementImage

- Kind: function
- Signature: (achievementId, onImageLoadedCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievementId", 
      "onImageLoadedCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/rare_achievements.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.getRareAchievementImageBig

- Kind: function
- Signature: (achievementId, onImageLoadedCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievementId", 
      "onImageLoadedCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/rare_achievements.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.getRareAchievementImageUrl

- Kind: function
- Signature: (urlName, achievementId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "urlName", 
      "achievementId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/rare_achievements.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.getRareAchievementText

- Kind: function
- Signature: (lang, achievementId, onTextLoadedCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "lang", 
      "achievementId", 
      "onTextLoadedCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/rare_achievements.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.RareAchievementsCache.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### gui.shared.utils.RareAchievementsCache.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- gui.shared.utils.RareAchievementsCache.IMAGE_PATH — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.IMAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.getConditions (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.getDescription (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.getImageData (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.getTitle (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.IRaresCache.request (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__getRareAchievementID (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onImageReceived (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onTextReceived (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.getConditions (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.getDescription (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.getHeroInfo (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.getImageData (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.getTitle (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — DECLARES_METHOD → gui.shared.utils.RareAchievementsCache.RaresCache.request (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache — INHERITS → skeletons.gui.shared.utils.IRaresCache (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache — IMPORTS → Event (Runtime module namespace reference)
- gui.shared.utils.RareAchievementsCache — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.shared.utils.RareAchievementsCache — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.utils.RareAchievementsCache — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:21Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 28 relationships.
