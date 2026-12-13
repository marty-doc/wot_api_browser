# gui.impl.lobby.crew.tooltips.crew_perks_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.crew_perks_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:42Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BoosterType", 
    "CrewPerksTooltip", 
    "CrewPerksTooltipBoosterModel", 
    "CrewPerksTooltipModel", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILL_LEVEL", 
    "PerkType", 
    "R", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MOVIES", 
    "UNLEARNABLE_SKILLS", 
    "ViewImpl", 
    "ViewSettings", 
    "copy", 
    "crewMemberRealSkillLevel", 
    "dependency", 
    "formatDescription", 
    "getBattleBooster", 
    "getMaxSkillsEffAndLikeOwnVehTman", 
    "getSkillDescription", 
    "getSkillParams", 
    "getTankmanSkill", 
    "getTmanWithSkill", 
    "getVehicleWithSkilledTman", 
    "isSkillLearnt", 
    "perks_constants", 
    "tankmanPersonalSkillLevel", 
    "tankmen", 
    "typing"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.BoosterType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EXTRA", 
    "NONE", 
    "ORDINARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip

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

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__handleHoverDisabledSkill

- Kind: method
- Signature: (self, skillBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__handleHoverLearnedSkill

- Kind: method
- Signature: (self, skillBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__handleHoverNewSkill

- Kind: method
- Signature: (self, skillBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__initSkillData

- Kind: method
- Signature: (self, skillLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getBonusRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getBoosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getIsIrrelevant

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getTankman

- Kind: method
- Signature: (self, tankmanId, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getVehicle

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._isGroupSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._isGroupSkillHasLowEff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._isGroupSkillHasUntrained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip.fillCurrentLvlInfo

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getImpact", 
    "getText", 
    "getValue", 
    "setImpact", 
    "setText", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.getImpact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.setImpact

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.setText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel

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

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getBoosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getBoostersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsAdvancedTooltipEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsAnyMemberUntrained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsAnyMemberWithLowEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsGroupSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getRealLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getSkillType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setBoosterType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setBoosters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsAdvancedTooltipEnable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsAnyMemberUntrained

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsAnyMemberWithLowEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsGroupSkill

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setRealLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setSkillType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache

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

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.PerkType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMMANDERSPECIAL", 
    "COMMON", 
    "EMPTY", 
    "MAIN", 
    "SITUATIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.SKILL_EFFICIENCY_UNTRAINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.crewMemberRealSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.formatDescription

- Kind: function
- Signature: (description, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.getBattleBooster

- Kind: function
- Signature: (vehicle, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.getMaxSkillsEffAndLikeOwnVehTman

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.getSkillDescription

- Kind: function
- Signature: (tankman, skill, skillLevel, skillBooster, isCmpSkill, isFakeSkillLvl, isIrrelevant)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.getSkillParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.getTmanWithSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.getVehicleWithSkilledTman

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.isSkillLearnt

- Kind: function
- Signature: (skillName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_tooltip.tankmanPersonalSkillLevel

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

- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.BoosterType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.getImpact (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.getText (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.getValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.setImpact (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.setText (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel.setValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipBoosterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getBoosterType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getBoosters (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getBoostersType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsAdvancedTooltipEnable (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsAnyMemberUntrained (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsAnyMemberWithLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getIsGroupSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getRealLevel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.getSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setBoosterType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setBoosters (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsAdvancedTooltipEnable (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsAnyMemberUntrained (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsAnyMemberWithLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setIsGroupSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setRealLevel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel.setSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltipModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__handleHoverDisabledSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__handleHoverLearnedSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__handleHoverNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._CrewPerksTooltip__initSkillData (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getBonusRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getBoosterType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._isGroupSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._isGroupSkillHasLowEff (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._isGroupSkillHasUntrained (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip.fillCurrentLvlInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.CrewPerksTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.PerkType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip — IMPORTS → copy (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip — IMPORTS → items.components.perks_constants (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.crew_perks_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:07Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 111 relationships.
