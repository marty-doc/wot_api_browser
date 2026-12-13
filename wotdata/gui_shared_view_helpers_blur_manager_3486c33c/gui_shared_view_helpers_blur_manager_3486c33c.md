# gui.shared.view_helpers.blur_manager runtime API

- Module: gui.shared.view_helpers.blur_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:50Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.shared.view_helpers.blur_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "Blur", 
    "BlurEffect", 
    "BlurManager", 
    "CachedBlur", 
    "GUI", 
    "IAppLoader", 
    "IBlurController", 
    "IBlurEffect", 
    "ImmediateSceneBlur", 
    "ImmediateSceneBlurConfig", 
    "Int32IDGenerator", 
    "SceneBlur", 
    "SceneBlurConfig", 
    "UILayerBlur", 
    "UILayerBlurConfig", 
    "_DEFAULT_BLUR_ANIM_REPEAT_COUNT", 
    "_DEFAULT_UI_BLUR_RADIUS", 
    "_SPACE", 
    "_idsGenerator", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "findFirst", 
    "isnan", 
    "listvalues", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### gui.shared.view_helpers.blur_manager.Blur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig", 
    "register", 
    "unregister"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.Blur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

### gui.shared.view_helpers.blur_manager.Blur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

### gui.shared.view_helpers.blur_manager.Blur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

### gui.shared.view_helpers.blur_manager.Blur.register

- Kind: method
- Signature: (cls, prevBlur, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

### gui.shared.view_helpers.blur_manager.Blur.unregister

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

### gui.shared.view_helpers.blur_manager.BlurEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "blurId", 
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBlurEffect"
  ]
}

### gui.shared.view_helpers.blur_manager.BlurEffect.blurId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurEffect.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurEffect.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

### gui.shared.view_helpers.blur_manager.BlurManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_activeBlur", 
    "_findBlurToRestore", 
    "_isBlurInCache", 
    "_validateCache", 
    "clear", 
    "fini", 
    "registerBlur", 
    "unregisterBlur", 
    "updateBlur"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.BlurManager._activeBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager._findBlurToRestore

- Kind: method
- Signature: (self, blurCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager._isBlurInCache

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager._validateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager.registerBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager.unregisterBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.BlurManager.updateBlur

- Kind: method
- Signature: (self, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

### gui.shared.view_helpers.blur_manager.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

### gui.shared.view_helpers.blur_manager.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

### gui.shared.view_helpers.blur_manager.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.view_helpers.blur_manager.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurController"
}

### gui.shared.view_helpers.blur_manager.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurController"
}

### gui.shared.view_helpers.blur_manager.IBlurEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

### gui.shared.view_helpers.blur_manager.IBlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur"
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur"
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur"
}

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.Int32IDGenerator"
}

### gui.shared.view_helpers.blur_manager.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.Int32IDGenerator"
}

### gui.shared.view_helpers.blur_manager.SceneBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_clearRects", 
    "_globalBlur", 
    "_rects", 
    "apply", 
    "disable", 
    "getSpecificConfig", 
    "unregister"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

### gui.shared.view_helpers.blur_manager.SceneBlur._clearRects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

### gui.shared.view_helpers.blur_manager.SceneBlur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

### gui.shared.view_helpers.blur_manager.SceneBlur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

### gui.shared.view_helpers.blur_manager.SceneBlur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

### gui.shared.view_helpers.blur_manager.SceneBlur.unregister

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

### gui.shared.view_helpers.blur_manager.SceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.UILayerBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

### gui.shared.view_helpers.blur_manager.UILayerBlur.apply

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur"
}

### gui.shared.view_helpers.blur_manager.UILayerBlur.disable

- Kind: method
- Signature: (cls, blur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur"
}

### gui.shared.view_helpers.blur_manager.UILayerBlur.getSpecificConfig

- Kind: method
- Signature: (cls, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur"
}

### gui.shared.view_helpers.blur_manager.UILayerBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager._DEFAULT_BLUR_ANIM_REPEAT_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.view_helpers.blur_manager._DEFAULT_UI_BLUR_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.view_helpers.blur_manager._SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager._idsGenerator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_Int32IDGenerator__currID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_Int32IDGenerator__nextID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.Int32IDGenerator"
}

### gui.shared.view_helpers.blur_manager._logger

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

### gui.shared.view_helpers.blur_manager.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.blur_manager.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.view_helpers.blur_manager.isnan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isnan(x) -> bool

Check if float x is not a number (NaN).

Attributes JSON:
{
  "callable": true
}

### gui.shared.view_helpers.blur_manager.listvalues

- Kind: function
- Signature: (d)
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

- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurEffect.updateConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.BlurEffect.blurId (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.BlurEffect — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.BlurEffect.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.BlurEffect — INHERITS → skeletons.gui.game_control.IBlurEffect (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._activeBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._findBlurToRestore (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._isBlurInCache (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager._validateCache (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.clear (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.registerBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.unregisterBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.BlurManager.updateBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.register (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Blur.unregister (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.addRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.changeRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.CachedBlur.removeRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.CachedBlur.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.CachedBlur — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.CachedBlur.enabled (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.init (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IBlurController — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurController.createBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurController — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.IBlurEffect.updateConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.IBlurEffect.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.IBlurEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur — INHERITS → gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.Int32IDGenerator.next (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator — DECLARES_PROPERTY → gui.shared.view_helpers.blur_manager.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.SceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur._clearRects (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.SceneBlur.unregister (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur — INHERITS → gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.UILayerBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.UILayerBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.UILayerBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.UILayerBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur — DECLARES_METHOD → gui.shared.view_helpers.blur_manager.UILayerBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur — INHERITS → gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager._SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.view_helpers.blur_manager — EXPOSES_RUNTIME_INSTANCE → ids_generators.Int32IDGenerator (Instance found in module global namespace)
- gui.shared.view_helpers.blur_manager — IMPORTS → GUI (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:50Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 91 relationships.
