# gui.impl.lobby.collection.tooltips.collection_item_tooltip_view runtime API

- Module: gui.impl.lobby.collection.tooltips.collection_item_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:17Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CollectionItemTooltipView", 
    "CollectionItemTooltipViewModel", 
    "ICollectionsSystemController", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "dependency", 
    "getCollectionRes", 
    "getImagePath", 
    "getItemName", 
    "getItemResKey"
  ]
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CollectionItemTooltipView__collectionId", 
    "_CollectionItemTooltipView__collectionsSystem", 
    "_CollectionItemTooltipView__getDescription", 
    "_CollectionItemTooltipView__getImage", 
    "_CollectionItemTooltipView__isDetailed", 
    "_CollectionItemTooltipView__item", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView._CollectionItemTooltipView__getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/tooltips/collection_item_tooltip_view.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView._CollectionItemTooltipView__getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/tooltips/collection_item_tooltip_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/collection/tooltips/collection_item_tooltip_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView"
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getImagePath", 
    "getIsDetailed", 
    "getIsReceived", 
    "getName", 
    "setDescription", 
    "setImagePath", 
    "setIsDetailed", 
    "setIsReceived", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getIsDetailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getIsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setImagePath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setIsDetailed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setIsReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/tooltips/collection_item_tooltip_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverseSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings"
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings"
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings"
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings"
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings"
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.getCollectionRes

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.getImagePath

- Kind: function
- Signature: (imageResource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imageResource"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/collections_helpers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.getItemName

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.getItemResKey

- Kind: function
- Signature: (collectionId, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collectionId", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/collections_helpers.py", 
    "first_line": 123, 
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

- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getIsDetailed (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getIsReceived (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.getName (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setIsDetailed (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setIsReceived (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel.setName (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView._CollectionItemTooltipView__getDescription (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView._CollectionItemTooltipView__getImage (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView — DECLARES_PROPERTY → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.CollectionItemTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — DECLARES_PROPERTY → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.collection.tooltips.collection_item_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:17Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 62 relationships.
