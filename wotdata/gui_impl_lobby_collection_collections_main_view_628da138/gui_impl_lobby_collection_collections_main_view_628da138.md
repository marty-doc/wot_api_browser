# gui.impl.lobby.collection.collections_main_view runtime API

- Module: gui.impl.lobby.collection.collections_main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:23Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### gui.impl.lobby.collection.collections_main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ACHIEVEMENTS_SOUND_SPACE", 
    "CollectionModel", 
    "CollectionsMainView", 
    "CollectionsMainViewModel", 
    "EVENT_BUS_SCOPE", 
    "ICollectionsSystemController", 
    "IGuiLoader", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLastShownCollectionBalance", 
    "isCompletedCollectionShown", 
    "isIntroShown", 
    "isNewCollection", 
    "replaceNoneKwargsModel", 
    "resetCollectionsTabCounter", 
    "setCollectionsUpdatedEntrySeen", 
    "setLastShownCollectionBalance", 
    "setLastShownNewCollection", 
    "setShownCompletedCollection", 
    "showCollectionWindow", 
    "showHangar"
  ]
}

### gui.impl.lobby.collection.collections_main_view.ACHIEVEMENTS_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCollectionId", 
    "getCompletionWasShown", 
    "getIsActive", 
    "getIsNew", 
    "getItemCount", 
    "getMaxCount", 
    "getName", 
    "getYear", 
    "setCollectionId", 
    "setCompletionWasShown", 
    "setIsActive", 
    "setIsNew", 
    "setItemCount", 
    "setMaxCount", 
    "setName", 
    "setYear"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getCompletionWasShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getItemCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getYear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setCollectionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setCompletionWasShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setItemCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setMaxCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setYear

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_CollectionsMainView__close", 
    "_CollectionsMainView__collectionsSystem", 
    "_CollectionsMainView__fillCollection", 
    "_CollectionsMainView__fillCollections", 
    "_CollectionsMainView__guiLoader", 
    "_CollectionsMainView__isIntroViewOpen", 
    "_CollectionsMainView__onBalanceUpdated", 
    "_CollectionsMainView__onCollectionViewClosed", 
    "_CollectionsMainView__onIntroViewClosed", 
    "_CollectionsMainView__onSettingsChanged", 
    "_CollectionsMainView__openCollection", 
    "_CollectionsMainView__setCompletionShown", 
    "_CollectionsMainView__setIsViewActive", 
    "_CollectionsMainView__setShownNewCollection", 
    "_CollectionsMainView__updateData", 
    "_CollectionsMainView__wasFirstActivation", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollection

- Kind: method
- Signature: (self, collectionModel, collectionID, collection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollections

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__isIntroViewOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onCollectionViewClosed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onIntroViewClosed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__openCollection

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setCompletionShown

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setIsViewActive

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setShownNewCollection

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__updateData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getCollections", 
    "getCollectionsType", 
    "getIsViewActive", 
    "onClose", 
    "onOpenCollection", 
    "onSetNewCollectionShown", 
    "setCollections", 
    "setCompletionWasShown", 
    "setIsViewActive"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollectionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getIsViewActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setCollections

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setIsViewActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

### gui.impl.lobby.collection.collections_main_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.collection.collections_main_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewFlags"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.collection.collections_main_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

### gui.impl.lobby.collection.collections_main_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

### gui.impl.lobby.collection.collections_main_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

### gui.impl.lobby.collection.collections_main_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

### gui.impl.lobby.collection.collections_main_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

### gui.impl.lobby.collection.collections_main_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

### gui.impl.lobby.collection.collections_main_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.collection.collections_main_view.getLastShownCollectionBalance

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.isCompletedCollectionShown

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.isIntroShown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.isNewCollection

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.resetCollectionsTabCounter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.setCollectionsUpdatedEntrySeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.setLastShownCollectionBalance

- Kind: function
- Signature: (collectionId, itemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.setLastShownNewCollection

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.setShownCompletedCollection

- Kind: function
- Signature: (collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.showCollectionWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.showHangar

- Kind: function
- Signature: ()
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

- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getCollectionId (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getCompletionWasShown (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getMaxCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getName (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.getYear (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setCollectionId (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setCompletionWasShown (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setMaxCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setName (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionModel.setYear (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollectionsType (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getIsViewActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setIsViewActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__close (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__isIntroViewOpen (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onBalanceUpdated (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onCollectionViewClosed (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onIntroViewClosed (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__openCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setCompletionShown (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setIsViewActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setShownNewCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__updateData (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getListeners (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView.activate (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.CollectionsMainView.deactivate (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.CollectionsMainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.collection.collections_main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.collection.collections_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.collection.collections_main_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.collection.collections_main_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:00Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 109 relationships.
