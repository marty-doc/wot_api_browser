# gui.impl.lobby.dialogs.quit_game_dialog runtime API

- Module: gui.impl.lobby.dialogs.quit_game_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:53Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.quit_game_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "BattleGUIKeyHandler", 
    "DialogButtons", 
    "DialogPresets", 
    "DialogWindow", 
    "EVENT_BUS_SCOPE", 
    "GUI", 
    "IAppLoader", 
    "QuitGameDialogWindow", 
    "R", 
    "_RESIZE_TRIGER_WIDTH", 
    "_logger", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.APP_NAME_SPACE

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

### gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "BUY_BATTLE_PASS", 
    "CUSTOMIZATION_INSTALL_BOUND", 
    "DEFAULT", 
    "ERROR", 
    "INFO", 
    "MAPS_BLACKLIST", 
    "QUIT_GAME", 
    "TROPHY_DEVICE_UPGRADE", 
    "WARNING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getButton

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onButtonClick

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._removeAllButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setAnimationHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setButtonEnabled

- Kind: method
- Signature: (self, buttonName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setIconHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setShowSoundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.bottomContentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.contentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader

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

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_QuitGameDialogWindow__appLoader", 
    "_QuitGameDialogWindow__onResize", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "handleEscKey"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._QuitGameDialogWindow__onResize

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._battleApp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog._RESIZE_TRIGER_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.dialogs.quit_game_dialog._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.quit_game_dialog.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_PROPERTY → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_PROPERTY → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — DECLARES_PROPERTY → gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._QuitGameDialogWindow__onResize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow.handleEscKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow — DECLARES_PROPERTY → gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._battleApp (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow — INHERITS → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow — INHERITS → gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.quit_game_dialog — IMPORTS → GUI (Runtime module namespace reference)
- gui.impl.lobby.dialogs.quit_game_dialog — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.dialogs.quit_game_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.quit_game_dialog — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:04Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 59 relationships.
