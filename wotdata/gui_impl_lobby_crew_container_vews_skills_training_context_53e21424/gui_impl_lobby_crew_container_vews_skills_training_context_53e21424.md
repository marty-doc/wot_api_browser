# gui.impl.lobby.crew.container_vews.skills_training.context runtime API

- Module: gui.impl.lobby.crew.container_vews.skills_training.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:08Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.skills_training.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "MAX_SKILL_LEVEL", 
    "NPS", 
    "SkillsTrainingViewContext", 
    "getTmanNewSkillCount"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getRetrainPrice", 
    "_getUniqueVoiceoverParams", 
    "_retrainPrice", 
    "_specialSounds", 
    "_voiceoverParams", 
    "retrainPrice", 
    "tankmanCurrentVehicle", 
    "tankmanNativeVehicle", 
    "update", 
    "voiceoverParams"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext._getRetrainPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.retrainPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.tankmanCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.tankmanNativeVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.voiceoverParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.NPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_activeSkillsForTTC", 
    "_availableSkillsData", 
    "_hoveredSkill", 
    "_role", 
    "_selectedSkills", 
    "_updateActiveSkillsForTTC", 
    "activeSkillsForTTC", 
    "areAllSkillsLearned", 
    "availableSkillsData", 
    "clearSelection", 
    "hoveredSkill", 
    "isAnySkillSelected", 
    "isMajorQualification", 
    "role", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillsAmount", 
    "totalSkillsAmount", 
    "update", 
    "updateHoveredSkill", 
    "updateSelectedSkills"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext._updateActiveSkillsForTTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.activeSkillsForTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.areAllSkillsLearned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.availableSkillsData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.clearSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.hoveredSkill

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.isAnySkillSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.isMajorQualification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.skillsAmount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.totalSkillsAmount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.updateHoveredSkill

- Kind: method
- Signature: (self, skillId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.updateSelectedSkills

- Kind: method
- Signature: (self, skillId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext"
}

### gui.impl.lobby.crew.container_vews.skills_training.context.getTmanNewSkillCount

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

- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.BasePersonalCaseContext — INHERITS → gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext._updateActiveSkillsForTTC (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.clearSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.updateHoveredSkill (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.updateSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.activeSkillsForTTC (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.areAllSkillsLearned (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.availableSkillsData (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.hoveredSkill (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.isAnySkillSelected (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.isMajorQualification (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.role (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.selectedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.selectedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.skillsAmount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext.totalSkillsAmount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.skills_training.context.SkillsTrainingViewContext — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:08Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 25 relationships.
