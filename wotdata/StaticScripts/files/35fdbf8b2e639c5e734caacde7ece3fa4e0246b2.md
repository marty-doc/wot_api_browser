# Static script analysis

- Source: scripts/client/last_stand/gui/scaleform/daapi/view/battle/hint_panel/plugins.pyc
- Source type: loose
- Package: 
- SHA-1: ac640e6ff8cf7e5231b7f9df33733beeda55ddb3
- Status: **BYTECODE_DECOMPILED**
- Module: plugins

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- updatePlugins — function (line 13)
  - Arguments: plugins
- LSHelpPlugin — class (line 20)
  - Bases: PreBattleHintPlugin
- LSHelpPlugin.__sessionProvider — assignment (line 21)
- LSHelpPlugin.isSuitable — classmethod (line 23)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- LSHelpPlugin._getHint — method (line 27)
  - Arguments: self
- LSHelpPlugin._getHint.keyName — assignment (line 28)
- LSHelpPlugin._getHint.key — assignment (line 29)
- LSHelpPlugin._getHint.pressText — assignment (line 30)
- LSHelpPlugin._getHint.hintText — assignment (line 31)
- LSHelpPlugin._canDisplayCustomHelpHint — method (line 34)
  - Arguments: self

## Imports and inheritance

- plugins -> __future__ (IMPORTS, line 2)
- plugins -> CommandMapping (IMPORTS, line 3)
- plugins -> gui.impl (IMPORTS, line 4)
- plugins -> helpers (IMPORTS, line 5)
- plugins -> skeletons.gui.battle_session (IMPORTS, line 6)
- plugins -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin (IMPORTS, line 7)
- plugins -> gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins (IMPORTS, line 8)
- plugins -> gui.impl.gen (IMPORTS, line 9)
- plugins -> gui.shared.utils.key_mapping (IMPORTS, line 10)
- plugins -> last_stand_common.last_stand_constants (IMPORTS, line 11)
- plugins.LSHelpPlugin -> PreBattleHintPlugin (INHERITS, line 20)

## Function and method calls

- updatePlugins -> plugins.pop (line 14)
- updatePlugins -> LSHelpPlugin.isSuitable (line 15)
- LSHelpPlugin -> dependency.descriptor (line 21)
- LSHelpPlugin.isSuitable -> cls.__sessionProvider.arenaVisitor.getArenaGuiType (line 25)
- LSHelpPlugin._getHint -> getReadableKey (line 28)
- LSHelpPlugin._getHint -> getVirtualKey (line 29)
- LSHelpPlugin._getHint -> backport.text (line 30)
- LSHelpPlugin._getHint -> R.strings.last_stand_battle.helpScreen.hint.press (line 30)
- LSHelpPlugin._getHint -> backport.text (line 31)
- LSHelpPlugin._getHint -> R.strings.last_stand_battle.helpScreen.hint.description (line 31)
- LSHelpPlugin._getHint -> HintData (line 32)

## Attribute access

- plugins.pop [LOAD] (line 14)
- LSHelpPlugin.isSuitable [LOAD] (line 15)
- dependency.descriptor [LOAD] (line 21)
- cls.__sessionProvider.arenaVisitor.getArenaGuiType [LOAD] (line 25)
- cls.__sessionProvider.arenaVisitor [LOAD] (line 25)
- cls.__sessionProvider [LOAD] (line 25)
- ARENA_GUI_TYPE.LAST_STAND [LOAD] (line 25)
- CommandMapping.CMD_SHOW_HELP [LOAD] (line 28)
- CommandMapping.CMD_SHOW_HELP [LOAD] (line 29)
- backport.text [LOAD] (line 30)
- R.strings.last_stand_battle.helpScreen.hint.press [LOAD] (line 30)
- R.strings.last_stand_battle.helpScreen.hint [LOAD] (line 30)
- R.strings.last_stand_battle.helpScreen [LOAD] (line 30)
- R.strings.last_stand_battle [LOAD] (line 30)
- R.strings [LOAD] (line 30)
- backport.text [LOAD] (line 31)
- R.strings.last_stand_battle.helpScreen.hint.description [LOAD] (line 31)
- R.strings.last_stand_battle.helpScreen.hint [LOAD] (line 31)
- R.strings.last_stand_battle.helpScreen [LOAD] (line 31)
- R.strings.last_stand_battle [LOAD] (line 31)
- R.strings [LOAD] (line 31)
- HintPriority.HELP [LOAD] (line 32)

## Control flow and exception handling

- IF in updatePlugins (line 15)
- RETURN in updatePlugins (line 17)
- RETURN in LSHelpPlugin.isSuitable (line 25)
- RETURN in LSHelpPlugin._getHint (line 32)
- RETURN in LSHelpPlugin._canDisplayCustomHelpHint (line 35)

## Name references

- plugins in updatePlugins (line 14)
- LSHelpPlugin in updatePlugins (line 15)
- plugins in updatePlugins (line 16)
- LSHelpPlugin in updatePlugins (line 16)
- plugins in updatePlugins (line 17)
- dependency in LSHelpPlugin (line 21)
- IBattleSessionProvider in LSHelpPlugin (line 21)
- cls in LSHelpPlugin.isSuitable (line 25)
- ARENA_GUI_TYPE in LSHelpPlugin.isSuitable (line 25)
- getReadableKey in LSHelpPlugin._getHint (line 28)
- CommandMapping in LSHelpPlugin._getHint (line 28)
- getVirtualKey in LSHelpPlugin._getHint (line 29)
- CommandMapping in LSHelpPlugin._getHint (line 29)
- backport in LSHelpPlugin._getHint (line 30)
- R in LSHelpPlugin._getHint (line 30)
- backport in LSHelpPlugin._getHint (line 31)
- R in LSHelpPlugin._getHint (line 31)
- HintData in LSHelpPlugin._getHint (line 32)
- key in LSHelpPlugin._getHint (line 32)
- keyName in LSHelpPlugin._getHint (line 32)
- False in LSHelpPlugin._getHint (line 32)
- pressText in LSHelpPlugin._getHint (line 32)
- hintText in LSHelpPlugin._getHint (line 32)
- HintPriority in LSHelpPlugin._getHint (line 32)
- False in LSHelpPlugin._getHint (line 32)
- True in LSHelpPlugin._canDisplayCustomHelpHint (line 35)
