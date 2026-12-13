# gui.impl.lobby.dog_tags.animated_dog_tag_composer runtime API

- Module: gui.impl.lobby.dog_tags.animated_dog_tag_composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:58:15Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dog_tags.animated_dog_tag_composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AnimatedDogTagComponent", 
    "AnimatedDogTagComposer", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DogTagComposerLobby", 
    "LUI_RULES", 
    "_logger", 
    "componentConfig", 
    "defaultdict", 
    "fillAdvancedAchievementModel", 
    "getAchievementByID", 
    "logging", 
    "typing", 
    "userSettings"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAnimation", 
    "getIsSelected", 
    "getIsShowInPrebattle", 
    "getRequiredAchievementType", 
    "requiredAchievement", 
    "setAnimation", 
    "setIsSelected", 
    "setIsShowInPrebattle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag.DtDogTag"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsShowInPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getRequiredAchievementType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.requiredAchievement

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsShowInPrebattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillItemsArray", 
    "fillAnimatedDogTags", 
    "fillEntryPoint", 
    "fillModel", 
    "fillRequiredAchievement", 
    "getInitialIndex", 
    "getSelectedDogTag"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer._fillItemsArray

- Kind: method
- Signature: (self, itemsArray, components, unlockedIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillAnimatedDogTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillRequiredAchievement

- Kind: method
- Signature: (self, model, unlockKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getInitialIndex

- Kind: method
- Signature: (self, itemsArray, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_DogTagComposerLobby__getComponentProgress", 
    "_DogTagComposerLobby__getUnlockThresholdForGrade", 
    "_createSection", 
    "_fillComponentModel", 
    "_fillItems", 
    "_fillSectionArray", 
    "_getCorrespondingCompModel", 
    "_getDossier", 
    "_getSortedKeys", 
    "_getVisibleComponents", 
    "_limitedUIController", 
    "fillEntryPoint", 
    "fillGrid", 
    "fillModel", 
    "getSelectedDogTag", 
    "isDogTagEquipped", 
    "lobbyContext", 
    "updateComponentModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Kind: method
- Signature: (compId, grade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._createSection

- Kind: method
- Signature: (self, components, unlockedIds, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillComponentModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillItems

- Kind: method
- Signature: (self, components, itemsArray, unlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillSectionArray

- Kind: method
- Signature: (self, section, components, unlockedComponents, sectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel

- Kind: method
- Signature: (viewModel, comp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getSortedKeys

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getVisibleComponents

- Kind: method
- Signature: (unlockedComponents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillGrid

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.isDogTagEquipped

- Kind: method
- Signature: (self, dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.updateComponentModel

- Kind: method
- Signature: (self, viewModel, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.componentConfig

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.fillAdvancedAchievementModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dog_tags.animated_dog_tag_composer.getAchievementByID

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

- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getAnimation (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getIsShowInPrebattle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.getRequiredAchievementType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setAnimation (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.setIsShowInPrebattle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent.requiredAchievement (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComponent — INHERITS → gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag.DtDogTag (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer._fillItemsArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillAnimatedDogTags (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.fillRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.AnimatedDogTagComposer — INHERITS → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.DogTagComposerLobby — INHERITS → gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tag_composer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:15Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 44 relationships.
