# gui.Scaleform.daapi.view.tooltips.tankman_builders runtime API

- Module: gui.Scaleform.daapi.view.tooltips.tankman_builders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:13Z
- Symbols: 190
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.tooltips.tankman_builders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "AdvancedTooltipView", 
    "AdvancedTooltipWindowBuilder", 
    "BattleRoyaleTankmanTooltipBuilder", 
    "CommanderBonusAdditionalTooltip", 
    "CommanderBonusTooltip", 
    "CommanderBonusTooltipData", 
    "CommanderBonusTooltipDataAdditional", 
    "CrewPerkTooltipData", 
    "CrewPerkTooltipDataAdditional", 
    "CrewPerksAdditionalTooltip", 
    "CrewPerksTooltip", 
    "DataBuilder", 
    "DecoratedTooltipWindow", 
    "EmptySkillTooltip", 
    "EmptySkillTooltipData", 
    "IBattleRoyaleController", 
    "IGoodiesCache", 
    "IItemsCache", 
    "MentorAssignmentTooltip", 
    "MentorAssignmentTooltipAdditional", 
    "MentorAssignmentTooltipData", 
    "MentorLicenseTooltipContext", 
    "MentorLicenseTooltipData", 
    "MentoringLicenseTooltip", 
    "NotRecruitedTankmanTooltipBuilder", 
    "R", 
    "SkillUntrainedAdditionalTooltip", 
    "SkillUntrainedTooltip", 
    "SkillUntrainedTooltipData", 
    "SkillUntrainedTooltipDataAdditional", 
    "SkillsEfficiencyTooltip", 
    "SkillsEfficiencyTooltipAdditional", 
    "SkillsEfficiencyTooltipData", 
    "SpecialTankmanTooltipBuilder", 
    "TANKMAN_MOVIES", 
    "TOOLTIPS_CONSTANTS", 
    "TOOLTIP_COMPONENT", 
    "TankmanTooltip", 
    "TankmanTooltipAdditional", 
    "TankmanTooltipData", 
    "ToolTipBaseData", 
    "ToolTipContext", 
    "TooltipWindowBuilder", 
    "WulfTooltipData", 
    "_advancedPerkCondition", 
    "absolute_import", 
    "advanced", 
    "backport", 
    "contexts", 
    "dependency", 
    "getTooltipBuilders", 
    "tankman"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView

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
    "_description", 
    "_header", 
    "_movie", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_adProvider", 
    "_condition", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder.supportAdvanced

- Kind: method
- Signature: (self, tooltipType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.BattleRoyaleTankmanTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleRoyaleTankmanTooltipBuilder__battleRoyaleController", 
    "_buildData"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.BattleRoyaleTankmanTooltipBuilder._buildData

- Kind: method
- Signature: (self, _advanced, invID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.BattleRoyaleTankmanTooltipBuilder"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip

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

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip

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

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData.getDisplayableData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipDataAdditional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipDataAdditional.getDisplayableData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipDataAdditional"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "buildToolTip", 
    "getDisplayableData", 
    "setSupportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData.buildToolTip

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData.getDisplayableData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData.setSupportAdvanced

- Kind: method
- Signature: (self, supportAdvanced)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipDataAdditional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipDataAdditional.getDisplayableData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipDataAdditional"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getBoosterType", 
    "_getVehicle", 
    "_isIrrelevant", 
    "_itemsCache", 
    "_onLoading", 
    "_showCrewAssist", 
    "_skill", 
    "_skillBooster", 
    "_skillIdx", 
    "_skillName", 
    "_tankman", 
    "_tankmanVehicle", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._getBoosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._isIrrelevant

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_CrewPerksTooltip__handleHoverDisabledSkill", 
    "_CrewPerksTooltip__handleHoverLearnedSkill", 
    "_CrewPerksTooltip__handleHoverNewSkill", 
    "_CrewPerksTooltip__initSkillData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customSkillType", 
    "_fillModel", 
    "_getBonusRole", 
    "_getBoosterType", 
    "_getIsIrrelevant", 
    "_getTankman", 
    "_getVehicle", 
    "_isAdvancedTooltipEnable", 
    "_isBonus", 
    "_isCmpSkill", 
    "_isFakeSkill", 
    "_isFakeSkillLvl", 
    "_isGroupSkill", 
    "_isGroupSkillHasLowEff", 
    "_isGroupSkillHasUntrained", 
    "_isIrrelevant", 
    "_isTmanTrainedVeh", 
    "_isUntrained", 
    "_itemsCache", 
    "_itemsFactory", 
    "_onLoading", 
    "_showAdditionalInfo", 
    "_skill", 
    "_skillBooster", 
    "_skillLevel", 
    "_skillLevelWithoutEff", 
    "_skillName", 
    "_tankman", 
    "_tankmanVehicle", 
    "fillCurrentLvlInfo", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__handleHoverDisabledSkill

- Kind: method
- Signature: (self, skillBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__handleHoverLearnedSkill

- Kind: method
- Signature: (self, skillBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__handleHoverNewSkill

- Kind: method
- Signature: (self, skillBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__initSkillData

- Kind: method
- Signature: (self, skillLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getBonusRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getBoosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getIsIrrelevant

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getTankman

- Kind: method
- Signature: (self, tankmanId, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getVehicle

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._isGroupSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._isGroupSkillHasLowEff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._isGroupSkillHasUntrained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip.fillCurrentLvlInfo

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildData", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.SimpleBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder._buildData

- Kind: method
- Signature: (self, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_skillIndex", 
    "_tankman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDisplayableData", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltipData.getDisplayableData

- Kind: method
- Signature: (self, tankmanId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache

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

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_itemsCache", 
    "_onLoading", 
    "sourceTmanID", 
    "targetTmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipAdditional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipAdditional.getDisplayableData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipAdditional"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipData.getDisplayableData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "goodiesCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipContext.buildItem

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getTooltipContent"
  ], 
  "bases": [
    "gui.shared.tooltips.WulfTooltipData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipData.getTooltipContent

- Kind: method
- Signature: (self, itemID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_MentoringLicenseTooltip__amount", 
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

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.NotRecruitedTankmanTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.NotRecruitedTankmanTooltipBuilder._buildData

- Kind: method
- Signature: (self, _advanced, invID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.NotRecruitedTankmanTooltipBuilder"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedAdditionalTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipDataAdditional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipDataAdditional.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipDataAdditional"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading", 
    "isShowDiscount", 
    "itemsCache", 
    "skillEfficiency", 
    "tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipAdditional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipAdditional.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipAdditional"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.SpecialTankmanTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TOOLTIP_COMPONENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BADGE", 
    "BATTLE_PASS", 
    "BLUEPRINT", 
    "BOOSTER", 
    "CAROUSEL", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CREW", 
    "CREW_BOOK", 
    "CUSTOMIZATION", 
    "CYBER_SPORT_UNIT", 
    "DEMOUNT_KIT", 
    "EPIC_BATTLE", 
    "FINAL_STATISTIC", 
    "FORTIFICATIONS", 
    "FULL_STATS", 
    "HANGAR", 
    "HANGAR_TUTORIAL", 
    "INVENTORY", 
    "MENTOR_LICENSE", 
    "MODULE_INFO", 
    "PERSONAL_CASE", 
    "PROFILE", 
    "PROFILE_VEHICLE", 
    "RANK", 
    "RECERTIFICATION_FORM", 
    "RESEARCH", 
    "RESERVE", 
    "SESSION_STATS", 
    "SETTINGS", 
    "SHOP", 
    "TECH_CUSTOMIZATION", 
    "TECH_MAIN", 
    "TRADE_IN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_TankmanTooltip__addModifier", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading", 
    "_setBonuses", 
    "_setVoiceoverReason", 
    "_specialSounds", 
    "isCalledFromCrewWidget", 
    "itemsCache", 
    "tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._TankmanTooltip__addModifier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._setBonuses

- Kind: method
- Signature: (self, vm, tankman, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._setVoiceoverReason

- Kind: method
- Signature: (self, vm, tankman, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipAdditional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipAdditional.getDisplayableData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipAdditional"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "app", 
    "buildToolTip", 
    "context", 
    "getDisplayableData", 
    "getType", 
    "isDynamic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.buildToolTip

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "buildItem", 
    "fieldsToExclude", 
    "getComponent", 
    "getParams", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.fieldsToExclude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TooltipWindowBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.TooltipWindowBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.TooltipWindowBuilder"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "buildToolTip", 
    "getDisplayableData", 
    "getTooltipContent"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData.buildToolTip

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData.getTooltipContent

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData"
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders._advancedPerkCondition

- Kind: function
- Signature: (skillName, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.tooltips.tankman_builders.getTooltipBuilders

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

- gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder.supportAdvanced (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.AdvancedTooltipWindowBuilder — INHERITS → gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.BattleRoyaleTankmanTooltipBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.BattleRoyaleTankmanTooltipBuilder._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.BattleRoyaleTankmanTooltipBuilder — INHERITS → gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip._fillModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusAdditionalTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipDataAdditional — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipDataAdditional.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipDataAdditional — INHERITS → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip._fillModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CommanderBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipDataAdditional — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipDataAdditional.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipDataAdditional — INHERITS → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData.buildToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData.setSupportAdvanced (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerkTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._fillModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._getBoosterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._isIrrelevant (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksAdditionalTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__handleHoverDisabledSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__handleHoverLearnedSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__handleHoverNewSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._CrewPerksTooltip__initSkillData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._fillModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getBonusRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getBoosterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getIsIrrelevant (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._isGroupSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._isGroupSkillHasLowEff (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._isGroupSkillHasUntrained (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip.fillCurrentLvlInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.CrewPerksTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.DataBuilder — INHERITS → gui.shared.tooltips.builders.SimpleBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.DecoratedTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.EmptySkillTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipAdditional — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipAdditional.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipAdditional — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip._fillModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorAssignmentTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipContext — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipContext.buildItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipData.getTooltipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentorLicenseTooltipData — INHERITS → gui.shared.tooltips.WulfTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.MentoringLicenseTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.NotRecruitedTankmanTooltipBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.NotRecruitedTankmanTooltipBuilder._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.NotRecruitedTankmanTooltipBuilder — INHERITS → gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedAdditionalTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipDataAdditional — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipDataAdditional.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipDataAdditional — INHERITS → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillUntrainedTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipAdditional — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipAdditional.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipAdditional — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip._fillModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SkillsEfficiencyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.SpecialTankmanTooltipBuilder — INHERITS → gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TOOLTIP_COMPONENT — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipAdditional — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipAdditional.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipAdditional — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._TankmanTooltip__addModifier (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._fillModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._setBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip._setVoiceoverReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TankmanTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.buildToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.isDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData.context (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipBaseData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.buildItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getParamsConfiguration (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getStatsConfiguration (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.getStatusConfiguration (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext.fieldsToExclude (Runtime property descriptor)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.ToolTipContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TooltipWindowBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.TooltipWindowBuilder.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.TooltipWindowBuilder — INHERITS → gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData.buildToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData — DECLARES_METHOD → gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData.getTooltipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.tankman_builders.WulfTooltipData — INHERITS → gui.shared.tooltips.ToolTipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.tankman_builders — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.tankman_builders — IMPORTS → gui.shared.tooltips.advanced (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.tankman_builders — IMPORTS → gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.tankman_builders — IMPORTS → gui.shared.tooltips.tankman (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.tankman_builders — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:13Z | runtime_introspection | Read-only REPL inventory: 190 symbols and 193 relationships.
