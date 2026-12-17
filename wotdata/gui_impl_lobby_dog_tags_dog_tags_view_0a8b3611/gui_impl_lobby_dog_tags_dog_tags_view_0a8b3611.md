# gui.impl.lobby.dog_tags.dog_tags_view runtime API

- Module: gui.impl.lobby.dog_tags.dog_tags_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:39Z
- Symbols: 269
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dog_tags.dog_tags_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "AnimatedDogTagComposer", 
    "BigWorld", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DEFAULT_DOG_TAGS_TAB", 
    "DOG_TAGS_CONFIG", 
    "DOG_TAG_INFO_PAGE_KEY", 
    "DedicationTooltip", 
    "DedicationTooltipModel", 
    "DogTagComposerLobby", 
    "DogTagsAccountHelper", 
    "DogTagsView", 
    "DogTagsViewKeys", 
    "DogTagsViewLogger", 
    "DogTagsViewModel", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "GradesTooltip", 
    "ILobbyContext", 
    "IWebController", 
    "R", 
    "RankedEfficiencyTooltip", 
    "ThreeMonthsTooltip", 
    "ThreeMonthsTooltipModel", 
    "TriumphTooltip", 
    "TriumphTooltipModel", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WWISE", 
    "_logger", 
    "args2params", 
    "attrgetter", 
    "backport", 
    "componentConfigAdapter", 
    "defaultdict", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getCurrentLocalServerTimestamp", 
    "getLobbyStateMachine", 
    "getTimeStructInLocal", 
    "logging", 
    "showBrowserOverlayView", 
    "switchHangarOverlaySoundFilter", 
    "typing", 
    "userSettings"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer._fillItemsArray

- Kind: method
- Signature: (self, itemsArray, components, unlockedIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemsArray", 
      "components", 
      "unlockedIds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillAnimatedDogTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewModel", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "dogtag", 
      "isUnlocked"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillRequiredAchievement

- Kind: method
- Signature: (self, model, unlockKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "unlockKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getInitialIndex

- Kind: method
- Signature: (self, itemsArray, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemsArray", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanProfile"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DEFAULT_DOG_TAGS_TAB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DOG_TAGS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DOG_TAG_INFO_PAGE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getComponentTitle", 
    "getCurrentGrade", 
    "getGradeValues", 
    "getProgressNumberType", 
    "setComponentTitle", 
    "setCurrentGrade", 
    "setGradeValues", 
    "setProgressNumberType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getComponentTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getCurrentGrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getGradeValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getProgressNumberType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setComponentTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setCurrentGrade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setGradeValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setProgressNumberType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dedication_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Kind: method
- Signature: (compId, grade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compId", 
      "grade"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._createSection

- Kind: method
- Signature: (self, components, unlockedIds, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "components", 
      "unlockedIds", 
      "sectionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillComponentModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentDef", 
      "model", 
      "isUnlocked"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillItems

- Kind: method
- Signature: (self, components, itemsArray, unlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "components", 
      "itemsArray", 
      "unlocked"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillSectionArray

- Kind: method
- Signature: (self, section, components, unlockedComponents, sectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "section", 
      "components", 
      "unlockedComponents", 
      "sectionType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getCorrespondingCompModel

- Kind: method
- Signature: (viewModel, comp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModel", 
      "comp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getSortedKeys

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getVisibleComponents

- Kind: method
- Signature: (unlockedComponents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "unlockedComponents"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillGrid

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "dogtag", 
      "isUnlocked"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanProfile"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.isDogTagEquipped

- Kind: method
- Signature: (self, dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dogTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.updateComponentModel

- Kind: method
- Signature: (self, viewModel, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "compId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_DogTags__handleResetNotifications", 
    "_DogTags__handleSynchNotifications", 
    "_DogTags__onGetCacheResponse", 
    "_DogTags__onUpdatePlayerDTCmdResponseReceived", 
    "_makeDisplayableDT", 
    "equipDT", 
    "getCache", 
    "getComponentProgress", 
    "getDisplayableDT", 
    "getDisplayableDTForComponents", 
    "getDogTagComponentForAccount", 
    "getSkillData", 
    "getUnlockedComps", 
    "getUnseenComps", 
    "getUnseenCoupledComps", 
    "getUnseenCustomizableComps", 
    "isSynchronized", 
    "lockComponentsDev", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setProgressDev", 
    "synchronize", 
    "unlockAllComponentsDev", 
    "unlockComponentsDev", 
    "updatePlayerDT", 
    "updateSetting", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleResetNotifications

- Kind: method
- Signature: (self, resetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleSynchNotifications

- Kind: method
- Signature: (self, dogTagsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dogTagsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onUpdatePlayerDTCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "requestID", 
      "errorStr", 
      "errorMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._makeDisplayableDT

- Kind: method
- Signature: (clanProfile, playerDT)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clanProfile", 
      "playerDT"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.equipDT

- Kind: method
- Signature: (background, engraving)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "background", 
      "engraving"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getComponentProgress

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDT

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanProfile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDTForComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compIds", 
      "clanProfile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDogTagComponentForAccount

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getSkillData

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnlockedComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCoupledComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCustomizableComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.lockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setProgressDev

- Kind: method
- Signature: (self, compId, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compId", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockAllComponentsDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updatePlayerDT

- Kind: method
- Signature: (self, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSetting

- Kind: method
- Signature: (self, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSettings

- Kind: method
- Signature: (self, showVictimsDogTag, showDogTagToKiller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "showVictimsDogTag", 
      "showDogTagToKiller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_DogTagsView__getComponentTabIdx", 
    "_DogTagsView__getSelectedTabIdx", 
    "_DogTagsView__isAnimatedDogTagEquipped", 
    "_DogTagsView__onBack", 
    "_DogTagsView__onDogTagDataChanged", 
    "_DogTagsView__onEquip", 
    "_DogTagsView__onInfoButtonClicked", 
    "_DogTagsView__onNewComponentHover", 
    "_DogTagsView__onOnboardingCloseClick", 
    "_DogTagsView__onPlayVideo", 
    "_DogTagsView__onServerSettingsChange", 
    "_DogTagsView__onTabSelected", 
    "_DogTagsView__onUpdateSelectedDT", 
    "_DogTagsView__switchTab", 
    "_DogTagsView__update", 
    "_DogTagsView__updateNotificationCounters", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_markComponentAsViewed", 
    "_onLoading", 
    "_soundsOnExit", 
    "_webCtrl", 
    "createToolTipContent", 
    "getCurrentDogTag", 
    "highlightComponent", 
    "lobbyContext", 
    "selectedBackground", 
    "selectedEngraving", 
    "setSelectedToEquippedDogTag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getComponentTabIdx

- Kind: method
- Signature: (compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getSelectedTabIdx

- Kind: method
- Signature: (highlightedComponentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "highlightedComponentId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__isAnimatedDogTagEquipped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onDogTagDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onInfoButtonClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onNewComponentHover

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onOnboardingCloseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onPlayVideo

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onTabSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onUpdateSelectedDT

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__switchTab

- Kind: method
- Signature: (self, newTab)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTab"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "highlightedComponentId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__updateNotificationCounters

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._markComponentAsViewed

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "highlightedComponentId", 
      "makeTopView"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._soundsOnExit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.getCurrentDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.highlightComponent

- Kind: method
- Signature: (self, highlightedComponentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "highlightedComponentId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedBackground

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedEngraving

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.setSelectedToEquippedDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "ANIMATED_DOG_TAG", 
    "DOG_TAG", 
    "HANGAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_parentScreen", 
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_initialize", 
    "equippedDogTag", 
    "getBackgroundGrid", 
    "getBackgroundGridType", 
    "getEngravingGrid", 
    "getEngravingGridType", 
    "getEquippedDogTagType", 
    "getIsAnimatedDogTagSelected", 
    "getIsTopView", 
    "getNewBackgroundComponentCount", 
    "getNewEngravingComponentCount", 
    "getNewEngravingDedicationCount", 
    "getNewEngravingSkillCount", 
    "getNewEngravingTriumphCount", 
    "getOnboardingEnabled", 
    "getTab", 
    "onBack", 
    "onEquip", 
    "onInfoButtonClick", 
    "onNewComponentHover", 
    "onOnboardingCloseClick", 
    "onPlayVideo", 
    "onReset", 
    "onTabSelect", 
    "onUpdateSelectedDT", 
    "setBackgroundGrid", 
    "setEngravingGrid", 
    "setIsAnimatedDogTagSelected", 
    "setIsTopView", 
    "setNewBackgroundComponentCount", 
    "setNewEngravingComponentCount", 
    "setNewEngravingDedicationCount", 
    "setNewEngravingSkillCount", 
    "setNewEngravingTriumphCount", 
    "setOnboardingEnabled", 
    "setTab"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.equippedDogTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGridType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGridType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEquippedDogTagType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsAnimatedDogTagSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsTopView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewBackgroundComponentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingComponentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingDedicationCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingSkillCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingTriumphCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getOnboardingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setBackgroundGrid

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setEngravingGrid

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsAnimatedDogTagSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsTopView

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewBackgroundComponentCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingComponentCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingDedicationCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingSkillCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingTriumphCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setOnboardingEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setTab

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/dog_tags_view_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip._onLoading

- Kind: method
- Signature: (self, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RankedEfficiencyTooltip__addCurrentSeason", 
    "_RankedEfficiencyTooltip__addFutureSeasons", 
    "_RankedEfficiencyTooltip__addPassedSeasons", 
    "_RankedEfficiencyTooltip__checkInLeague", 
    "_RankedEfficiencyTooltip__getPassedSeasonEfficiency", 
    "_RankedEfficiencyTooltip__getSeasonModel", 
    "_RankedEfficiencyTooltip__itemsCache", 
    "_RankedEfficiencyTooltip__rankedController", 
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

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason

- Kind: method
- Signature: (self, itemsArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsArr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons

- Kind: method
- Signature: (self, itemsArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsArr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons

- Kind: method
- Signature: (self, itemsArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsArr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "efficiency", 
      "state", 
      "efficiencyState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getMonthRes", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._getMonthRes

- Kind: method
- Signature: (monthNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "monthNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._onLoading

- Kind: method
- Signature: (self, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCurrentMonth", 
    "getHighlightedIndex", 
    "getMonthNames", 
    "getMonthlyValues", 
    "getProgressNumberType", 
    "setCurrentMonth", 
    "setHighlightedIndex", 
    "setMonthNames", 
    "setMonthlyValues", 
    "setProgressNumberType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getCurrentMonth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getHighlightedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthlyValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getProgressNumberType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setCurrentMonth

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setHighlightedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthNames

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthlyValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setProgressNumberType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/three_months_tooltip_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getComponentTitle", 
    "getCurrentGrade", 
    "getGradeValues", 
    "getProgressNumberType", 
    "setComponentTitle", 
    "setCurrentGrade", 
    "setGradeValues", 
    "setProgressNumberType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getComponentTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getCurrentGrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getGradeValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getProgressNumberType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setComponentTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setCurrentGrade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setGradeValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setProgressNumberType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/triumph_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.dog_tags_view._logger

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

### gui.impl.lobby.dog_tags.dog_tags_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.attrgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.componentConfigAdapter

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

### gui.impl.lobby.dog_tags.dog_tags_view.defaultdict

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
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.getCurrentLocalServerTimestamp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.getTimeStructInLocal

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.showBrowserOverlayView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.dog_tags_view.switchHangarOverlaySoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "on"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/sounds/filters.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer._fillItemsArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillAnimatedDogTags (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer — INHERITS → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltip — INHERITS → gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby — INHERITS → gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleResetNotifications (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleSynchNotifications (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onGetCacheResponse (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onUpdatePlayerDTCmdResponseReceived (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._makeDisplayableDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.equipDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDTForComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDogTagComponentForAccount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getSkillData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnlockedComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCoupledComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCustomizableComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.isSynchronized (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.lockComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setAccount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setProgressDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.synchronize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockAllComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updatePlayerDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSetting (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.logClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.onViewOpen (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger — INHERITS → uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGridType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGridType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEquippedDogTagType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsAnimatedDogTagSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsTopView (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewBackgroundComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingDedicationCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingSkillCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingTriumphCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getOnboardingEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getTab (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setBackgroundGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setEngravingGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsAnimatedDogTagSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsTopView (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewBackgroundComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingDedicationCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingSkillCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingTriumphCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setOnboardingEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setTab (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.equippedDogTag (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getComponentTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getSelectedTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__isAnimatedDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onBack (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onEquip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onInfoButtonClicked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onNewComponentHover (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onOnboardingCloseClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onPlayVideo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onTabSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onUpdateSelectedDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__switchTab (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__updateNotificationCounters (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._markComponentAsViewed (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._soundsOnExit (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.getCurrentDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.highlightComponent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.setSelectedToEquippedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedBackground (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedEngraving (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getCurrentMonth (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getHighlightedIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthNames (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthlyValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setCurrentMonth (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setHighlightedIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthNames (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthlyValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._getMonthRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltip — INHERITS → gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.attrgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tags_view — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tags_view — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → WWISE (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:39Z | runtime_introspection | Read-only REPL inventory: 269 symbols and 269 relationships.
