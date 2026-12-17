# gui.game_loading.view.splash_screen runtime API

- Module: gui.game_loading.view.splash_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:23Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.game_loading.view.splash_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALWAYS_SHOW_SPLASH_SCREEN", 
    "BigWorld", 
    "DEFAULT_VIDEO_BUFFERING_TIME", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "GuiDirReader", 
    "MASTER_VOLUME_DEFAULT", 
    "SCALEFORM_SWF_PATH_V3", 
    "SPLASHSCREENCONSTANTS", 
    "ScaleformFileLoader", 
    "Settings", 
    "SplashScreen", 
    "SplashScreenMeta", 
    "VIDEO_FADE_OUT_TIME", 
    "_VideoSettings", 
    "_logger", 
    "account_shared", 
    "createSplashScreen", 
    "game_loading_bindings", 
    "getCompulsoryVideoSettings", 
    "gui", 
    "logging", 
    "mustShowSplashScreen", 
    "namedtuple", 
    "typing", 
    "uniprof", 
    "versionChanged"
  ]
}

### gui.game_loading.view.splash_screen.ALWAYS_SHOW_SPLASH_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_loading.view.splash_screen.DEFAULT_VIDEO_BUFFERING_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ExternalFlashComponent__invokeUnregisterEvent", 
    "_ExternalFlashComponent__tryToInvokeRegisterEvent", 
    "afterCreate", 
    "alias", 
    "close", 
    "createExternalComponent", 
    "getScale", 
    "getSize", 
    "invokeRegisterComponentForReplay", 
    "owner", 
    "setOwner", 
    "setScale", 
    "setSize", 
    "startPlugins"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
  ]
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent"
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.invokeRegisterComponentForReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.owner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent"
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.setOwner

- Kind: method
- Signature: (self, owner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "owner"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashComponent.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExternalFlashSettings(alias, url, rootPath, initCallback)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "initCallback", 
    "rootPath", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExternalFlashSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExternalFlashSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashSettings"
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings.initCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashSettings"
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings.rootPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashSettings"
}

### gui.game_loading.view.splash_screen.ExternalFlashSettings.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.view.splash_screen.ExternalFlashSettings"
}

### gui.game_loading.view.splash_screen.GuiDirReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SCALEFORM_STARTUP_VIDEO_MASK", 
    "SCALEFORM_STARTUP_VIDEO_PATH", 
    "VIDEO_EXTENSION", 
    "computeVideoParams", 
    "getAvailableIntroVideoFiles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.view.splash_screen.GuiDirReader.computeVideoParams

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.GuiDirReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiDirReader.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.GuiDirReader.getAvailableIntroVideoFiles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.GuiDirReader", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/GuiDirReader.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.MASTER_VOLUME_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.view.splash_screen.SCALEFORM_SWF_PATH_V3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_loading.view.splash_screen.SPLASHSCREENCONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "ON_SPLASH_SCREEN_LOADED_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.view.splash_screen.SplashScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_allVideosComplete", 
    "_bufferTime", 
    "_canSkip", 
    "_currentMovie", 
    "_destroy", 
    "_getVideoVolume", 
    "_height", 
    "_movieFiles", 
    "_nextMovie", 
    "_populate", 
    "_sendDataToFlash", 
    "_soundValue", 
    "_width", 
    "_writeSetting", 
    "applicationVisibilityChanged", 
    "fadeOutComplete", 
    "onComplete", 
    "onDelete", 
    "onError", 
    "onLoad", 
    "setStageSize", 
    "tryToSkip", 
    "turnDAAPIon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
  ]
}

### gui.game_loading.view.splash_screen.SplashScreen._allVideosComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen._getVideoVolume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen._nextMovie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen._sendDataToFlash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.applicationVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.fadeOutComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.onComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.onDelete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.onLoad

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.setStageSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.tryToSkip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreen.turnDAAPIon

- Kind: method
- Signature: (self, setScript, movieClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreen", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setScript", 
      "movieClip"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreenMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_fadeOutS", 
    "as_playVideoS", 
    "as_setSizeS", 
    "fadeOutComplete", 
    "onComplete", 
    "onError"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.game_loading.view.splash_screen.SplashScreenMeta.as_fadeOutS

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreenMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SplashScreenMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreenMeta.as_playVideoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreenMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SplashScreenMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreenMeta.as_setSizeS

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreenMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SplashScreenMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreenMeta.fadeOutComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreenMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SplashScreenMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreenMeta.onComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreenMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SplashScreenMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.SplashScreenMeta.onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen.SplashScreenMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SplashScreenMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.VIDEO_FADE_OUT_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.view.splash_screen._VideoSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_VideoSettings(canBeSkipped,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canBeSkipped"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_loading.view.splash_screen._VideoSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen._VideoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen._VideoSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _VideoSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen._VideoSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen._VideoSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _VideoSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_loading.view.splash_screen._VideoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_loading.view.splash_screen._VideoSettings.canBeSkipped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.view.splash_screen._VideoSettings"
}

### gui.game_loading.view.splash_screen._logger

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

### gui.game_loading.view.splash_screen.createSplashScreen

- Kind: function
- Signature: (preferences)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "preferences"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.getCompulsoryVideoSettings

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.mustShowSplashScreen

- Kind: function
- Signature: (userPrefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "userPrefs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.view.splash_screen.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.view.splash_screen.versionChanged

- Kind: function
- Signature: (userPrefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "userPrefs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/view/splash_screen.py", 
    "first_line": 48, 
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

- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.close (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_PROPERTY → gui.game_loading.view.splash_screen.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — DECLARES_PROPERTY → gui.game_loading.view.splash_screen.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — INHERITS → gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.game_loading.view.splash_screen.ExternalFlashComponent — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashSettings._make (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — DECLARES_METHOD → gui.game_loading.view.splash_screen.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — DECLARES_PROPERTY → gui.game_loading.view.splash_screen.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — DECLARES_PROPERTY → gui.game_loading.view.splash_screen.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — DECLARES_PROPERTY → gui.game_loading.view.splash_screen.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — DECLARES_PROPERTY → gui.game_loading.view.splash_screen.ExternalFlashSettings.url (Runtime property descriptor)
- gui.game_loading.view.splash_screen.ExternalFlashSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_loading.view.splash_screen.GuiDirReader — DECLARES_METHOD → gui.game_loading.view.splash_screen.GuiDirReader.computeVideoParams (Runtime class dictionary)
- gui.game_loading.view.splash_screen.GuiDirReader — DECLARES_METHOD → gui.game_loading.view.splash_screen.GuiDirReader.getAvailableIntroVideoFiles (Runtime class dictionary)
- gui.game_loading.view.splash_screen.GuiDirReader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.view.splash_screen.SPLASHSCREENCONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.view.splash_screen.SplashScreenMeta — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreenMeta.as_fadeOutS (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreenMeta — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreenMeta.as_playVideoS (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreenMeta — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreenMeta.as_setSizeS (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreenMeta — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreenMeta.fadeOutComplete (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreenMeta — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreenMeta.onComplete (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreenMeta — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreenMeta.onError (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreenMeta — INHERITS → gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen._allVideosComplete (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen._destroy (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen._getVideoVolume (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen._nextMovie (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen._populate (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen._sendDataToFlash (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.applicationVisibilityChanged (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.fadeOutComplete (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.onComplete (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.onDelete (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.onError (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.onLoad (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.setStageSize (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.tryToSkip (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — DECLARES_METHOD → gui.game_loading.view.splash_screen.SplashScreen.turnDAAPIon (Runtime class dictionary)
- gui.game_loading.view.splash_screen.SplashScreen — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.game_loading.view.splash_screen.SplashScreen — INHERITS → gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta (Runtime class __bases__)
- gui.game_loading.view.splash_screen._VideoSettings — DECLARES_METHOD → gui.game_loading.view.splash_screen._VideoSettings._asdict (Runtime class dictionary)
- gui.game_loading.view.splash_screen._VideoSettings — DECLARES_METHOD → gui.game_loading.view.splash_screen._VideoSettings._make (Runtime class dictionary)
- gui.game_loading.view.splash_screen._VideoSettings — DECLARES_METHOD → gui.game_loading.view.splash_screen._VideoSettings._replace (Runtime class dictionary)
- gui.game_loading.view.splash_screen._VideoSettings — DECLARES_PROPERTY → gui.game_loading.view.splash_screen._VideoSettings.canBeSkipped (Runtime property descriptor)
- gui.game_loading.view.splash_screen._VideoSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_loading.view.splash_screen — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.view.splash_screen — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → ScaleformFileLoader (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → Settings (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → account_shared (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → gui (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → logging (Runtime module namespace reference)
- gui.game_loading.view.splash_screen — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:23Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 67 relationships.
