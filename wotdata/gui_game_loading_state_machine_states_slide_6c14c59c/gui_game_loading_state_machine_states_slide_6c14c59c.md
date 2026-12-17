# gui.game_loading.state_machine.states.slide runtime API

- Module: gui.game_loading.state_machine.states.slide
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:22Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.slide

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseState", 
    "BaseViewResourcesTickingState", 
    "ImageViewSettingsModel", 
    "InfoStyles", 
    "ResMgr", 
    "SlideState", 
    "StateFlags", 
    "StaticSlideState", 
    "TickingMode", 
    "_isImageFileExists", 
    "_logger", 
    "_showImage", 
    "game_loading_bindings", 
    "loggers", 
    "normalizeGfImagePath", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.slide.BaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "_releaseWaiting", 
    "_resetWaiting", 
    "_waiting", 
    "clear", 
    "initWaiting", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.game_loading.state_machine.states.slide.BaseState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseState._releaseWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseState._resetWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseState.initWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "waiting", 
      "releaseOnStateExit", 
      "resetOnStateEnter"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseState.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_beforeView", 
    "_minDurationEventTime", 
    "_onMinDurationTimeReached", 
    "_overriddenViewTime", 
    "_resources", 
    "_selectResource", 
    "_stop", 
    "_task", 
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._beforeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._onMinDurationTimeReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._selectResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._view

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.ImageViewSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.slide.InfoStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHINA", 
    "DEFAULT", 
    "KOREA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.game_loading.state_machine.states.slide.SlideState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_beforeView", 
    "_firstImageToShow", 
    "_firstShownImage", 
    "_imageViewSettings", 
    "_lastShownImage", 
    "_onMinDurationTimeReached", 
    "_selectResource", 
    "_startFromFirstShownImage", 
    "_stop", 
    "_view", 
    "lastShownImage", 
    "setImage"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
  ]
}

### gui.game_loading.state_machine.states.slide.SlideState._beforeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.SlideState._onMinDurationTimeReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.SlideState._selectResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.SlideState._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.SlideState._view

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.SlideState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

### gui.game_loading.state_machine.states.slide.SlideState.setImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.slide.StaticSlideState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_image", 
    "_imageViewSettings", 
    "_images", 
    "_onEntered", 
    "_onExited", 
    "lastShownImage", 
    "setImage", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.slide.StaticSlideState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.StaticSlideState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.StaticSlideState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState"
}

### gui.game_loading.state_machine.states.slide.StaticSlideState.setImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.StaticSlideState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState"
}

### gui.game_loading.state_machine.states.slide.TickingMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_loading.state_machine.states.slide._isImageFileExists

- Kind: function
- Signature: (image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.game_loading.state_machine.states.slide._showImage

- Kind: function
- Signature: (image, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "image", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.slide.normalizeGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imgPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/utils/path.py", 
    "first_line": 17, 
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

- gui.game_loading.state_machine.states.slide.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseState._releaseWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseState._resetWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseState.initWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseState.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.ImageViewSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.InfoStyles — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.InfoStyles — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.SlideState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.SlideState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.SlideState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.SlideState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.SlideState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.SlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.slide.SlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.slide.SlideState — INHERITS → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.StaticSlideState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.StaticSlideState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.slide.StaticSlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.StaticSlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.slide.StaticSlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.slide.StaticSlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.slide.StaticSlideState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.slide.StaticSlideState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.slide — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.game_loading.state_machine.states.slide — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.slide — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.slide — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:22Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 39 relationships.
