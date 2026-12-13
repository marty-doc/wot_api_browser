# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/ribbons_panel.pyc
- Source type: loose
- Package: 
- SHA-1: f899a478104b408a5f8f16a832d1e3b209270095
- Status: **BYTECODE_DECOMPILED**
- Module: ribbons_panel

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PveRibbonsPanel — class (line 5)
  - Bases: BattleRibbonsPanel
- PveRibbonsPanel._populate — method (line 7)
  - Arguments: self
- PveRibbonsPanel._populate.ctrl — assignment (line 9)
- PveRibbonsPanel._dispose — method (line 14)
  - Arguments: self
- PveRibbonsPanel._dispose.ctrl — assignment (line 15)
- PveRibbonsPanel._onPostMortemSwitched — method (line 21)
  - Arguments: self

## Imports and inheritance

- ribbons_panel -> __future__ (IMPORTS, line 2)
- ribbons_panel -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel (IMPORTS, line 3)
- ribbons_panel.PveRibbonsPanel -> BattleRibbonsPanel (INHERITS, line 5)

## Function and method calls

- PveRibbonsPanel._populate -> super()._populate (line 8)
- PveRibbonsPanel._populate -> super (line 8)
- PveRibbonsPanel._dispose -> super()._dispose (line 18)
- PveRibbonsPanel._dispose -> super (line 18)
- PveRibbonsPanel._onPostMortemSwitched -> self.sessionProvider.getCtx().isPlayerObserver (line 22)
- PveRibbonsPanel._onPostMortemSwitched -> self.sessionProvider.getCtx (line 22)
- PveRibbonsPanel._onPostMortemSwitched -> self._ribbonsAggregator.clearRibbonsData (line 23)
- PveRibbonsPanel._onPostMortemSwitched -> self.as_resetS (line 24)

## Attribute access

- super()._populate [LOAD] (line 8)
- self.sessionProvider.shared.vehicleState [LOAD] (line 9)
- self.sessionProvider.shared [LOAD] (line 9)
- self.sessionProvider [LOAD] (line 9)
- ctrl.onPostMortemSwitched [STORE] (line 11)
- self._onPostMortemSwitched [LOAD] (line 11)
- self.sessionProvider.shared.vehicleState [LOAD] (line 15)
- self.sessionProvider.shared [LOAD] (line 15)
- self.sessionProvider [LOAD] (line 15)
- ctrl.onPostMortemSwitched [STORE] (line 17)
- self._onPostMortemSwitched [LOAD] (line 17)
- super()._dispose [LOAD] (line 18)
- self.sessionProvider.getCtx().isPlayerObserver [LOAD] (line 22)
- self.sessionProvider.getCtx [LOAD] (line 22)
- self.sessionProvider [LOAD] (line 22)
- self._ribbonsAggregator.clearRibbonsData [LOAD] (line 23)
- self._ribbonsAggregator [LOAD] (line 23)
- self.as_resetS [LOAD] (line 24)

## Control flow and exception handling

- IF in PveRibbonsPanel._populate (line 10)
- AUGMENTED_ASSIGNMENT in PveRibbonsPanel._populate (line 11)
- RETURN in PveRibbonsPanel._populate (line 12)
- IF in PveRibbonsPanel._dispose (line 16)
- AUGMENTED_ASSIGNMENT in PveRibbonsPanel._dispose (line 17)
- RETURN in PveRibbonsPanel._dispose (line 19)
- IF in PveRibbonsPanel._onPostMortemSwitched (line 22)

## Name references

- super in PveRibbonsPanel._populate (line 8)
- PveRibbonsPanel in PveRibbonsPanel._populate (line 8)
- self in PveRibbonsPanel._populate (line 8)
- self in PveRibbonsPanel._populate (line 9)
- ctrl in PveRibbonsPanel._populate (line 10)
- None in PveRibbonsPanel._populate (line 10)
- ctrl in PveRibbonsPanel._populate (line 11)
- self in PveRibbonsPanel._populate (line 11)
- self in PveRibbonsPanel._dispose (line 15)
- ctrl in PveRibbonsPanel._dispose (line 16)
- None in PveRibbonsPanel._dispose (line 16)
- ctrl in PveRibbonsPanel._dispose (line 17)
- self in PveRibbonsPanel._dispose (line 17)
- super in PveRibbonsPanel._dispose (line 18)
- PveRibbonsPanel in PveRibbonsPanel._dispose (line 18)
- self in PveRibbonsPanel._dispose (line 18)
- self in PveRibbonsPanel._onPostMortemSwitched (line 22)
- self in PveRibbonsPanel._onPostMortemSwitched (line 23)
- self in PveRibbonsPanel._onPostMortemSwitched (line 24)
