# gui.impl.lobby.tooltips.battle_efficiency_tooltips_views runtime API

- Module: gui.impl.lobby.tooltips.battle_efficiency_tooltips_views
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:56Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleEfficiencyTooltipsPacker", 
    "BattleResultsCriticalDamageTooltipView", 
    "BattleResultsStatsTooltipView", 
    "CriticalDamageTooltipModel", 
    "CriticalDamageTooltipPacker", 
    "EfficiencyTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "hasPresenter"
  ]
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TOOLTIPS", 
    "_getEfficiencyParameter"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
  ]
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker._getEfficiencyParameter

- Kind: method
- Signature: (paramType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleResultsCriticalDamageTooltipView__packContent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent

- Kind: method
- Signature: (view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleResultsStatsTooltipView__packContent", 
    "_TOOLTIPS_PACKER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent

- Kind: method
- Signature: (view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "_initialize", 
    "getDetails", 
    "getDetailsType", 
    "getParamType", 
    "setDetails", 
    "setParamType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getParamType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setDetails

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setParamType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_packDetails", 
    "_packDetailsGroup", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetails

- Kind: method
- Signature: (cls, detailsModel, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetailsGroup

- Kind: method
- Signature: (detailsModel, crits, groupType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getDetails", 
    "getDetailsType", 
    "getIcon", 
    "getStatuses", 
    "getStatusesType", 
    "getTitle", 
    "setDescription", 
    "setDetails", 
    "setIcon", 
    "setStatuses", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDetails

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setStatuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl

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

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings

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

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.hasPresenter

- Kind: function
- Signature: (defReturn=, abortAction=)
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

- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView — DECLARES_PROPERTY → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView — DECLARES_PROPERTY → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetailsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getParamType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setParamType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetailsGroup (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker.packTooltip (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetailsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatuses (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatusesType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setStatuses (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:56Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 59 relationships.
