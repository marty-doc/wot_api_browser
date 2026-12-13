# gui.impl.lobby.crew.tooltips.commander_bonus_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.commander_bonus_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:05Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "COMMANDER_BONUS", 
    "CommanderBonusTooltip", 
    "CrewPerksTooltipModel", 
    "DEF_COMMANDER_BONUS", 
    "IItemsCache", 
    "MAX_SKILLS_EFFICIENCY", 
    "R", 
    "SkillTypeName", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "dependency"
  ]
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.COMMANDER_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip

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

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getBoosterType", 
    "getBoosters", 
    "getBoostersType", 
    "getEfficiency", 
    "getIsAdvancedTooltipEnable", 
    "getIsAnyMemberUntrained", 
    "getIsAnyMemberWithLowEfficiency", 
    "getIsGroupSkill", 
    "getRealLevel", 
    "getSkillType", 
    "setBoosterType", 
    "setBoosters", 
    "setEfficiency", 
    "setIsAdvancedTooltipEnable", 
    "setIsAnyMemberUntrained", 
    "setIsAnyMemberWithLowEfficiency", 
    "setIsGroupSkill", 
    "setRealLevel", 
    "setSkillType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel"
  ]
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getBoosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getBoostersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsAdvancedTooltipEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsAnyMemberUntrained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsAnyMemberWithLowEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsGroupSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getRealLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getSkillType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setBoosterType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setBoosters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsAdvancedTooltipEnable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsAnyMemberUntrained

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsAnyMemberWithLowEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsGroupSkill

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setRealLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setSkillType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.DEF_COMMANDER_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache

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

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.SkillTypeName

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

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CommanderBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getBoosterType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getBoosters (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getBoostersType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsAdvancedTooltipEnable (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsAnyMemberUntrained (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsAnyMemberWithLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getIsGroupSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getRealLevel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.getSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setBoosterType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setBoosters (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsAdvancedTooltipEnable (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsAnyMemberUntrained (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsAnyMemberWithLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setIsGroupSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setRealLevel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel.setSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.CrewPerksTooltipModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.SkillTypeName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.commander_bonus_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:05Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 60 relationships.
