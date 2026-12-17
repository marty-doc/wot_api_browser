# gui.impl.lobby.dog_tags.animated_dog_tags_view runtime API

- Module: gui.impl.lobby.dog_tags.animated_dog_tags_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:37Z
- Symbols: 190
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dog_tags.animated_dog_tags_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ACC_DASHBOARD_SOUND_SPACE", 
    "AnimatedDogTagComposer", 
    "AnimatedDogTagsView", 
    "AnimatedDogTagsViewLogger", 
    "AnimatedDogTagsViewModel", 
    "BigWorld", 
    "CatalogAnimatedDogTagTooltip", 
    "DOG_TAGS_CONFIG", 
    "DogTagButtons", 
    "DogTagKeys", 
    "DogTagsViewKeys", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IWebController", 
    "PlayerDogTagStorage", 
    "R", 
    "UnlockedComponentsStorage", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WWISE", 
    "Waiting", 
    "_getCatalogCallback", 
    "_logger", 
    "args2params", 
    "backport", 
    "createAdvancedAchievementsCatalogInitAchievementIDs", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "partial", 
    "showAdvancedAchievementsCatalogView", 
    "showAnimatedDogTags", 
    "showBrowserOverlayView", 
    "typing", 
    "userSettings"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ACC_DASHBOARD_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer._fillItemsArray

- Kind: method
- Signature: (self, itemsArray, components, unlockedIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillAnimatedDogTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillRequiredAchievement

- Kind: method
- Signature: (self, model, unlockKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.getInitialIndex

- Kind: method
- Signature: (self, itemsArray, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_AnimatedDogTagsView__initBackgroundId", 
    "_AnimatedDogTagsView__initEngravingId", 
    "_AnimatedDogTagsView__onClose", 
    "_AnimatedDogTagsView__onDogTagDataChanged", 
    "_AnimatedDogTagsView__onEquip", 
    "_AnimatedDogTagsView__onGoToAchievement", 
    "_AnimatedDogTagsView__onHideNewBubble", 
    "_AnimatedDogTagsView__onInfoButtonClicked", 
    "_AnimatedDogTagsView__onOnboardingCloseClick", 
    "_AnimatedDogTagsView__onPlayVideo", 
    "_AnimatedDogTagsView__onServerSettingsChange", 
    "_AnimatedDogTagsView__uiLogger", 
    "_AnimatedDogTagsView__update", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_composer", 
    "_dogTagsHelper", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_webCtrl", 
    "createToolTipContent", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onDogTagDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onEquip

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onGoToAchievement

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onHideNewBubble

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onInfoButtonClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onOnboardingCloseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onPlayVideo

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AnimatedDogTagsViewLogger__getStateInfo", 
    "_parentScreen", 
    "logClick", 
    "logClickAchievement", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger._AnimatedDogTagsViewLogger__getStateInfo

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/dog_tags/logger.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger", 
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
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger.logClickAchievement

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger", 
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
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDogTags", 
    "getDogTagsType", 
    "getInitialIndex", 
    "getOnboardingEnabled", 
    "onClose", 
    "onEquip", 
    "onGoToAchievement", 
    "onHideNewBubble", 
    "onInfoButtonClick", 
    "onOnboardingCloseClick", 
    "onPlayVideo", 
    "setDogTags", 
    "setInitialIndex", 
    "setOnboardingEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getDogTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getDogTagsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getInitialIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getOnboardingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.setDogTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.setInitialIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.setOnboardingEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/animated_dog_tags_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_CatalogAnimatedDogTagTooltip__achievementsController", 
    "_CatalogAnimatedDogTagTooltip__backgroundId", 
    "_CatalogAnimatedDogTagTooltip__composer", 
    "_CatalogAnimatedDogTagTooltip__dogTagsHelper", 
    "_CatalogAnimatedDogTagTooltip__engravingId", 
    "_CatalogAnimatedDogTagTooltip__getRequiredAchievement", 
    "_CatalogAnimatedDogTagTooltip__uiLogger", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "getLogInfo", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement

- Kind: method
- Signature: (self, backgroundId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "backgroundId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._onLoading

- Kind: method
- Signature: (self, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip.getLogInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.DOG_TAGS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.DogTagButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "INFO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.DogTagKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACHIEVEMENT_CARD", 
    "ANIMATION_TOOLTIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.DogTagsViewKeys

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.GUI_SETTINGS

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buildComponentForAccount", 
    "buildPlayerDogTag", 
    "default", 
    "empty", 
    "get", 
    "getData", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.buildComponentForAccount

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.buildPlayerDogTag

- Kind: method
- Signature: (self, compIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compIds"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "default", 
    "empty", 
    "getAll", 
    "isUnlocked", 
    "key"
  ], 
  "bases": [
    "dog_tags_common.dog_tags_storage.Storage"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.default

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.isUnlocked

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/dog_tags_storage.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.VIEW_ALIAS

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewFlags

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewFlags", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings", 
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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings"
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view._getCatalogCallback

- Kind: function
- Signature: (backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tags_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view._logger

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.args2params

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

### gui.impl.lobby.dog_tags.animated_dog_tags_view.createAdvancedAchievementsCatalogInitAchievementIDs

- Kind: function
- Signature: (achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.showAdvancedAchievementsCatalogView

- Kind: function
- Signature: (initAchievementIDs, achievementCategory, closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "initAchievementIDs", 
      "achievementCategory", 
      "closeCallback", 
      "parentScreen"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2807, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.showAnimatedDogTags

- Kind: function
- Signature: (initBackgroundId=0, initEngravingId=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "initBackgroundId", 
      "initEngravingId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.animated_dog_tags_view.showBrowserOverlayView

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer._fillItemsArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillAnimatedDogTags (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.fillRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagComposer — INHERITS → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger._AnimatedDogTagsViewLogger__getStateInfo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger.logClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger.logClickAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger.onViewOpen (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewLogger — INHERITS → uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getDogTags (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getDogTagsType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.getOnboardingEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.setDogTags (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.setInitialIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel.setOnboardingEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onClose (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onEquip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onGoToAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onHideNewBubble (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onInfoButtonClicked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onOnboardingCloseClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onPlayVideo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._AnimatedDogTagsView__update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._getEvents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.AnimatedDogTagsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._onLoaded (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip.getLogInfo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.CatalogAnimatedDogTagTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.DogTagButtons — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.DogTagKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.DogTagsViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.buildComponentForAccount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.buildPlayerDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.default (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.empty (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.get (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage.getData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.PlayerDogTagStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.default (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.empty (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.getAll (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.UnlockedComponentsStorage — INHERITS → dog_tags_common.dog_tags_storage.Storage (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — DECLARES_METHOD → gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → WWISE (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.animated_dog_tags_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:37Z | runtime_introspection | Read-only REPL inventory: 190 symbols and 192 relationships.
