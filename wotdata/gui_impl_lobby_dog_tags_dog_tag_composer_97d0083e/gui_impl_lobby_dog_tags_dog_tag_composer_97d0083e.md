# gui.impl.lobby.dog_tags.dog_tag_composer runtime API

- Module: gui.impl.lobby.dog_tags.dog_tag_composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:54Z
- Symbols: 170
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dog_tags.dog_tag_composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BackgroundSection", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "CoupledSection", 
    "DictIterator", 
    "DogTagComposerClient", 
    "DogTagComposerLobby", 
    "DogTagModel", 
    "DtComponent", 
    "DtGridSection", 
    "EngravingSection", 
    "Enum", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IN_SECTION_ORDER_WEIGHT", 
    "LUI_RULES", 
    "NO_PROGRESS", 
    "PURPOSE_TO_TOOLTIP_PURPOSE_GROUP_MAP", 
    "SECTION_BY_PURPOSE", 
    "SECTION_ORDER_MAP", 
    "SECTION_TYPE_BY_COMPONENT_VIEW_TYPE", 
    "SectionType", 
    "SourceData", 
    "TooltipPurposeGroup", 
    "_logger", 
    "componentConfig", 
    "customRound", 
    "defaultdict", 
    "dependency", 
    "formatComponentValue", 
    "getCoupledDogTagProgress", 
    "getLanguageCode", 
    "logging", 
    "replace_none_kwargs", 
    "typing", 
    "userSettings"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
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

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose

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

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType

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

### gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Animated", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_dict", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "MAX_NAME_LENGTH", 
    "getAnimationSrc", 
    "getBottomPlateImage", 
    "getComponentDescription", 
    "getComponentImage", 
    "getComponentImageFullPath", 
    "getComponentTitle", 
    "getComponentTitleRes", 
    "getComponentType", 
    "getDefaultBackgroundImageFullPath", 
    "getPurposeGroupRes", 
    "getPurposeRes", 
    "getPurposeTooltipRes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getAnimationSrc

- Kind: method
- Signature: (animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getBottomPlateImage

- Kind: method
- Signature: (backgroundId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentDescription

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitle

- Kind: method
- Signature: (cls, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitleRes

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentType

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Kind: method
- Signature: (size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeRes

- Kind: method
- Signature: (purpose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby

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

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Kind: method
- Signature: (compId, grade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._createSection

- Kind: method
- Signature: (self, components, unlockedIds, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillComponentModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillItems

- Kind: method
- Signature: (self, components, itemsArray, unlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillSectionArray

- Kind: method
- Signature: (self, section, components, unlockedComponents, sectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel

- Kind: method
- Signature: (viewModel, comp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getSortedKeys

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getVisibleComponents

- Kind: method
- Signature: (unlockedComponents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillGrid

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.isDogTagEquipped

- Kind: method
- Signature: (self, dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.updateComponentModel

- Kind: method
- Signature: (self, viewModel, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getBackground", 
    "getCounter", 
    "getEngraving", 
    "getIsEmptyCounter", 
    "getIsHighlighted", 
    "getIsSelected", 
    "onClick", 
    "setBackground", 
    "setCounter", 
    "setEngraving", 
    "setIsEmptyCounter", 
    "setIsHighlighted", 
    "setIsSelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getEngraving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsEmptyCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsHighlighted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setEngraving

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsEmptyCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsHighlighted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getCurrentGrade", 
    "getCurrentGradeValue", 
    "getCurrentProgress", 
    "getDisplayableProgress", 
    "getId", 
    "getIsDemoted", 
    "getIsDeprecated", 
    "getIsExternalUnlockOnly", 
    "getIsLocked", 
    "getIsNew", 
    "getNextGradeValue", 
    "getProgressNumberType", 
    "getPurpose", 
    "getType", 
    "setCurrentGrade", 
    "setCurrentGradeValue", 
    "setCurrentProgress", 
    "setDisplayableProgress", 
    "setId", 
    "setIsDemoted", 
    "setIsDeprecated", 
    "setIsExternalUnlockOnly", 
    "setIsLocked", 
    "setIsNew", 
    "setNextGradeValue", 
    "setProgressNumberType", 
    "setPurpose", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGradeValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getDisplayableProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDemoted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDeprecated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsExternalUnlockOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getNextGradeValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getProgressNumberType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getPurpose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGrade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGradeValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setDisplayableProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDemoted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDeprecated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsExternalUnlockOnly

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setNextGradeValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setProgressNumberType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setPurpose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getTitle", 
    "getTooltipDescription", 
    "getTooltipTitle", 
    "setItems", 
    "setTitle", 
    "setTooltipDescription", 
    "setTooltipTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEDICATION", 
    "SKILL", 
    "TRIUMPH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.Enum"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache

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

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.NO_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.dog_tags.dog_tag_composer.SectionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "COUPLED", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.SourceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "DEPRECATED_ONLY", 
    "NON_DEPRECATED_ONLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEDICATION", 
    "SEASON", 
    "TRIUMPH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tag_composer._logger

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

### gui.impl.lobby.dog_tags.dog_tag_composer.componentConfig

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

### gui.impl.lobby.dog_tags.dog_tag_composer.customRound

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict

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

### gui.impl.lobby.dog_tags.dog_tag_composer.formatComponentValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dog_tags.dog_tag_composer.getCoupledDogTagProgress

- Kind: function
- Signature: (accDossierDescr, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dog_tags.dog_tag_composer.getLanguageCode

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dog_tags.dog_tag_composer.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dog_tags.dog_tag_composer.BackgroundSection — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.CoupledSection — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.get (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.items (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iteritems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.iterkeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.itervalues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.keys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator.values (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DictIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerClient — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby — INHERITS → gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getEngraving (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsEmptyCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsHighlighted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setEngraving (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsEmptyCounter (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsHighlighted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DogTagModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getDisplayableProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getId (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDemoted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsDeprecated (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsExternalUnlockOnly (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getIsNew (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getNextGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getPurpose (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.getType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setDisplayableProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setId (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDemoted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsDeprecated (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsExternalUnlockOnly (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setIsNew (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setNextGradeValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setPurpose (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent.setType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtComponent — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getItemsType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.getTooltipTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipDescription (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection.setTooltipTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.DtGridSection — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.EngravingSection — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.Enum — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isInited (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController.version (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tag_composer.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.SectionType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.SourceData — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.TooltipPurposeGroup — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tag_composer — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_composer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_composer — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tag_composer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:19Z | runtime_introspection | Read-only REPL inventory: 170 symbols and 168 relationships.
