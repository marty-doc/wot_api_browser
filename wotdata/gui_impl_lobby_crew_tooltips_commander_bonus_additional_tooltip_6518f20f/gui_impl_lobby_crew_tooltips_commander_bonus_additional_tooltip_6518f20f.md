# gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:05Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ANIMATION_NAME", 
    "COMMANDER_BONUS", 
    "CommanderBonusAdditionalTooltip", 
    "CrewPerksAdditionalTooltipModel", 
    "DEF_COMMANDER_BONUS", 
    "IItemsCache", 
    "R", 
    "SkillTypeName", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "dependency"
  ]
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ANIMATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.COMMANDER_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_itemsCache", 
    "_onLoading", 
    "_tankman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getAnimationName", 
    "getInfo", 
    "getIsDisabled", 
    "getPopularityList", 
    "getPopularityListType", 
    "getShowSkillProgression", 
    "getSkillProgressionType", 
    "getSkillType", 
    "setAnimationName", 
    "setInfo", 
    "setIsDisabled", 
    "setPopularityList", 
    "setShowSkillProgression", 
    "setSkillType", 
    "skillProgression"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel"
  ]
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getAnimationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getShowSkillProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillProgressionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setAnimationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setPopularityList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setShowSkillProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setSkillType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.skillProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.DEF_COMMANDER_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache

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

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.SkillTypeName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CommanderBonusAdditionalTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getAnimationName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityList (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityListType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getShowSkillProgression (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillProgressionType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setAnimationName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setPopularityList (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setShowSkillProgression (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.setSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel.skillProgression (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.CrewPerksAdditionalTooltipModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.SkillTypeName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.commander_bonus_additional_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:05Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 56 relationships.
