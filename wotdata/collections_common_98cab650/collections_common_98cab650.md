# collections_common runtime API

- Module: collections_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:01Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### collections_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COLLECTIONS_PREFIX", 
    "COLLECTION_ITEM_TYPE_NAMES", 
    "Collection", 
    "CollectionItem", 
    "CollectionRelatedItems", 
    "CollectionsConfig", 
    "UNUSABLE_COLLECTION_ENTITIES", 
    "USABLE_COLLECTION_ENTITIES", 
    "absolute_import", 
    "deepcopy", 
    "g_collectionsRelatedItems", 
    "isCollectionsPrefix", 
    "makeCollectionItemEntitlementName", 
    "makeCollectionRewardEntitlementName", 
    "namedtuple", 
    "typing", 
    "viewitems"
  ]
}

### collections_common.COLLECTIONS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### collections_common.Collection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Collection__packItemConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "collections_common.Collection"
  ]
}

### collections_common.Collection._Collection__packItemConfigs

- Kind: method
- Signature: (cls, dataToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dataToUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.Collection.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.Collection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.Collection.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.Collection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.CollectionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "collections_common.CollectionItem"
  ]
}

### collections_common.CollectionItem.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.CollectionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.CollectionRelatedItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "items", 
    "setData"
  ], 
  "bases": []
}

### collections_common.CollectionRelatedItems.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "collections_common.CollectionRelatedItems"
}

### collections_common.CollectionRelatedItems.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.CollectionRelatedItems", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.CollectionsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CollectionsConfig__packCollectionConfigs", 
    "_CollectionsConfig__rawData", 
    "getCollection", 
    "getRawData", 
    "replace"
  ], 
  "bases": [
    "collections_common.CollectionsConfig"
  ]
}

### collections_common.CollectionsConfig._CollectionsConfig__packCollectionConfigs

- Kind: method
- Signature: (cls, dataToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.CollectionsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dataToUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.CollectionsConfig.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.CollectionsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.CollectionsConfig.getRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.CollectionsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.CollectionsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections_common.CollectionsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.isCollectionsPrefix

- Kind: function
- Signature: (itemName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.makeCollectionItemEntitlementName

- Kind: function
- Signature: (collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.makeCollectionRewardEntitlementName

- Kind: function
- Signature: (collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/collections_common.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections_common.namedtuple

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

### collections_common.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- collections_common.CollectionItem — DECLARES_METHOD → collections_common.CollectionItem.defaults (Runtime class dictionary)
- collections_common.CollectionItem — INHERITS → collections_common.CollectionItem (Runtime class __bases__)
- collections_common.CollectionRelatedItems — DECLARES_METHOD → collections_common.CollectionRelatedItems.setData (Runtime class dictionary)
- collections_common.CollectionRelatedItems — DECLARES_PROPERTY → collections_common.CollectionRelatedItems.items (Runtime property descriptor)
- collections_common.CollectionsConfig — DECLARES_METHOD → collections_common.CollectionsConfig._CollectionsConfig__packCollectionConfigs (Runtime class dictionary)
- collections_common.CollectionsConfig — DECLARES_METHOD → collections_common.CollectionsConfig.getCollection (Runtime class dictionary)
- collections_common.CollectionsConfig — DECLARES_METHOD → collections_common.CollectionsConfig.getRawData (Runtime class dictionary)
- collections_common.CollectionsConfig — DECLARES_METHOD → collections_common.CollectionsConfig.replace (Runtime class dictionary)
- collections_common.CollectionsConfig — INHERITS → collections_common.CollectionsConfig (Runtime class __bases__)
- collections_common.Collection — DECLARES_METHOD → collections_common.Collection._Collection__packItemConfigs (Runtime class dictionary)
- collections_common.Collection — DECLARES_METHOD → collections_common.Collection.defaults (Runtime class dictionary)
- collections_common.Collection — DECLARES_METHOD → collections_common.Collection.replace (Runtime class dictionary)
- collections_common.Collection — INHERITS → collections_common.Collection (Runtime class __bases__)
- collections_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:01Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 14 relationships.
