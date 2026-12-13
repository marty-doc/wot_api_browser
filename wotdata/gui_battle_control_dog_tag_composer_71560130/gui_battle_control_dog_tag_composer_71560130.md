# gui.battle_control.dog_tag_composer runtime API

- Module: gui.battle_control.dog_tag_composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:27Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.battle_control.dog_tag_composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ComponentPurpose", 
    "ComponentViewType", 
    "DisplayableDogTag", 
    "DogTagComposerClient", 
    "DogTagComposerInBattleGF", 
    "DogTagComposerInBattleSF", 
    "STARTING_GRADE_OFFSET", 
    "absolute_import", 
    "formatComponentValue", 
    "getLanguageCode", 
    "layoutComposer"
  ]
}

### gui.battle_control.dog_tag_composer.ComponentPurpose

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

### gui.battle_control.dog_tag_composer.ComponentViewType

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

### gui.battle_control.dog_tag_composer.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.ComponentViewType"
}

### gui.battle_control.dog_tag_composer.DisplayableDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.dog_tag_composer.DisplayableDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

### gui.battle_control.dog_tag_composer.DisplayableDogTag.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

### gui.battle_control.dog_tag_composer.DisplayableDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

### gui.battle_control.dog_tag_composer.DisplayableDogTag.getNickName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DisplayableDogTag"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient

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

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getAnimationSrc

- Kind: method
- Signature: (animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getBottomPlateImage

- Kind: method
- Signature: (backgroundId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentDescription

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitle

- Kind: method
- Signature: (cls, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitleRes

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentType

- Kind: method
- Signature: (componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Kind: method
- Signature: (size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeRes

- Kind: method
- Signature: (purpose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes

- Kind: method
- Signature: (purposeGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fillModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF.fillModel

- Kind: method
- Signature: (self, model, dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF"
}

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getModel", 
    "getModelFromDict"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModel

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

### gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModelFromDict

- Kind: method
- Signature: (self, dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

### gui.battle_control.dog_tag_composer.STARTING_GRADE_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.dog_tag_composer.formatComponentValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.dog_tag_composer.getLanguageCode

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.dog_tag_composer.layoutComposer

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.dog_tag_composer.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.ComponentViewType — DECLARES_METHOD → gui.battle_control.dog_tag_composer.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DisplayableDogTag — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DisplayableDogTag.fromDict (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DisplayableDogTag.getClanTag (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DisplayableDogTag.getNickName (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DisplayableDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerClient — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF.fillModel (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleGF — INHERITS → gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModel (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF — DECLARES_METHOD → gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF.getModelFromDict (Runtime class dictionary)
- gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF — INHERITS → gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.battle_control.dog_tag_composer — EXPOSES_RUNTIME_INSTANCE → gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:17Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 27 relationships.
