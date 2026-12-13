# comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter runtime API

- Module: comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:47Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleResultsSubPresenter", 
    "Comp7BansModel", 
    "Comp7VehicleBanSubPresenter", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "fillVehicleModel", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "bannedByAlliesVehicle", 
    "bannedByEnemiesVehicle", 
    "getAlliesVotes", 
    "getBannedByAlliesVehicleType", 
    "getBannedByEnemiesVehicleType", 
    "getEnemyVotes", 
    "getIsAlliesRandomlySelected", 
    "getIsEnabled", 
    "getIsEnemyRandomlySelected", 
    "setAlliesVotes", 
    "setEnemyVotes", 
    "setIsAlliesRandomlySelected", 
    "setIsEnabled", 
    "setIsEnemyRandomlySelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByAlliesVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByEnemiesVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getAlliesVotes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByAlliesVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByEnemiesVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getEnemyVotes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsAlliesRandomlySelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnemyRandomlySelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setAlliesVotes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setEnemyVotes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsAlliesRandomlySelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnemyRandomlySelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7VehicleBanSubPresenter__itemsCache", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache"
}

### comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.fillVehicleModel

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

- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getAlliesVotes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByAlliesVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getBannedByEnemiesVehicleType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getEnemyVotes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsAlliesRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.getIsEnemyRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setAlliesVotes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setEnemyVotes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsAlliesRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.setIsEnemyRandomlySelected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByAlliesVehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel.bannedByEnemiesVehicle (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7BansModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.Comp7VehicleBanSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.vehicle_ban_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:59Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 39 relationships.
