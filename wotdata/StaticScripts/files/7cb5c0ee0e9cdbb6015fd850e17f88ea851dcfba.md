# Static script analysis

- Source: scripts/client/gui/impl/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 5953f75e9db8e470d062b0830c463d32253388a6
- Status: **BYTECODE_DECOMPILED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 8)
- getGuiImplConfig — function (line 10)
  - Arguments: manager
- getGuiImplConfig.loader — assignment (line 15)
- getGuiImplConfig.notifications — assignment (line 18)
- getGuiImplConfig.tracker — assignment (line 19)
- getGuiImplConfig.windowLoader — assignment (line 23)
- getGuiImplConfig.fullscreen — assignment (line 27)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> typing (IMPORTS, line 3)
- __init__ -> skeletons.gui.game_control (IMPORTS, line 4)
- __init__ -> skeletons.gui.impl (IMPORTS, line 5)
- __init__ -> helpers.dependency (IMPORTS, line 7)
- __init__ -> gui.impl.gui_loader (IMPORTS, line 11)
- __init__ -> gui.impl.pub.fullscreen_manager (IMPORTS, line 12)
- __init__ -> gui.impl.pub.notification_window_controller (IMPORTS, line 13)
- __init__ -> gui.impl.pub.window_loader_controller (IMPORTS, line 14)

## Function and method calls

- getGuiImplConfig -> GuiLoader (line 15)
- getGuiImplConfig -> loader.init (line 16)
- getGuiImplConfig -> manager.addInstance (line 17)
- getGuiImplConfig -> NotificationWindowController (line 18)
- getGuiImplConfig -> manager.getService (line 19)
- getGuiImplConfig -> tracker.addController (line 20)
- getGuiImplConfig -> notifications.init (line 21)
- getGuiImplConfig -> manager.addInstance (line 22)
- getGuiImplConfig -> WindowLoaderController (line 23)
- getGuiImplConfig -> tracker.addController (line 24)
- getGuiImplConfig -> windowLoader.init (line 25)
- getGuiImplConfig -> manager.addInstance (line 26)
- getGuiImplConfig -> FullscreenManager (line 27)
- getGuiImplConfig -> fullscreen.init (line 28)
- getGuiImplConfig -> manager.addInstance (line 29)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 6)
- loader.init [LOAD] (line 16)
- manager.addInstance [LOAD] (line 17)
- manager.getService [LOAD] (line 19)
- tracker.addController [LOAD] (line 20)
- notifications.init [LOAD] (line 21)
- manager.addInstance [LOAD] (line 22)
- tracker.addController [LOAD] (line 24)
- windowLoader.init [LOAD] (line 25)
- manager.addInstance [LOAD] (line 26)
- fullscreen.init [LOAD] (line 28)
- manager.addInstance [LOAD] (line 29)

## Control flow and exception handling

- IF in __init__ (line 6)

## Name references

- typing in __init__ (line 6)
- GuiLoader in getGuiImplConfig (line 15)
- loader in getGuiImplConfig (line 16)
- manager in getGuiImplConfig (line 17)
- IGuiLoader in getGuiImplConfig (line 17)
- loader in getGuiImplConfig (line 17)
- NotificationWindowController in getGuiImplConfig (line 18)
- manager in getGuiImplConfig (line 19)
- IGameStateTracker in getGuiImplConfig (line 19)
- tracker in getGuiImplConfig (line 20)
- notifications in getGuiImplConfig (line 20)
- notifications in getGuiImplConfig (line 21)
- manager in getGuiImplConfig (line 22)
- INotificationWindowController in getGuiImplConfig (line 22)
- notifications in getGuiImplConfig (line 22)
- WindowLoaderController in getGuiImplConfig (line 23)
- tracker in getGuiImplConfig (line 24)
- windowLoader in getGuiImplConfig (line 24)
- windowLoader in getGuiImplConfig (line 25)
- manager in getGuiImplConfig (line 26)
- WindowLoaderController in getGuiImplConfig (line 26)
- windowLoader in getGuiImplConfig (line 26)
- FullscreenManager in getGuiImplConfig (line 27)
- fullscreen in getGuiImplConfig (line 28)
- manager in getGuiImplConfig (line 29)
- IFullscreenManager in getGuiImplConfig (line 29)
- fullscreen in getGuiImplConfig (line 29)
