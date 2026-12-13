# fun_random.gui.battle_results.sub_presenters.fun_battle_info runtime API

- Module: fun_random.gui.battle_results.sub_presenters.fun_battle_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:50Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.sub_presenters.fun_battle_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleResultsSubPresenter", 
    "FunBattleInfoSubPresenter", 
    "FunRandomBattleInfo", 
    "FunRandomBattleInfoModel", 
    "absolute_import", 
    "typing"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter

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

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PACKER_CLS", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BATTLE_TYPE", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.battle_info.BattleInfo", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getAssetsPointer", 
    "getBattleType", 
    "getSubModeAssetsPointer", 
    "setAssetsPointer", 
    "setBattleType", 
    "setSubModeAssetsPointer"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.battle_info_model.BattleInfoModel"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.getSubModeAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.setAssetsPointer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.setBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel"
}

### fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.setSubModeAssetsPointer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunBattleInfoSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.getBattleType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.getSubModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.setBattleType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel.setSubModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfoModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.battle_info_model.BattleInfoModel (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info.FunRandomBattleInfo — INHERITS → gui.battle_results.presenters.packers.battle_info.BattleInfo (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_battle_info — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:04Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 26 relationships.
