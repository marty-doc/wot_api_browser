# Static script analysis

- Source: scripts/client/comp7_core/gui/impl/battle/ammunition_panel/prebattle_ammunition_panel_view.pyc
- Source type: loose
- Package: 
- SHA-1: 555abf801d077ffef75ab98a680f382b4bd24fcd
- Status: **BYTECODE_DECOMPILED**
- Module: prebattle_ammunition_panel_view

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7CorePrebattleAmmunitionPanelView — class (line 7)
  - Bases: PrebattleAmmunitionPanelView
- Comp7CorePrebattleAmmunitionPanelView.__slots__ — assignment (line 8)
- Comp7CorePrebattleAmmunitionPanelView._modeController — property (line 10)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7CorePrebattleAmmunitionPanelView.createToolTip — method (line 14)
  - Arguments: self; event
- Comp7CorePrebattleAmmunitionPanelView.createToolTip.window — assignment (line 16)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle — method (line 23)
  - Arguments: self; vehicle; fullUpdate
  - Defaults: Name(id='True', ctx=Load())

## Imports and inheritance

- prebattle_ammunition_panel_view -> __future__ (IMPORTS, line 2)
- prebattle_ammunition_panel_view -> comp7_core.gui.shared.tooltips.comp7_core_tooltips (IMPORTS, line 3)
- prebattle_ammunition_panel_view -> gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view (IMPORTS, line 4)
- prebattle_ammunition_panel_view -> gui.impl.pub (IMPORTS, line 5)
- prebattle_ammunition_panel_view.Comp7CorePrebattleAmmunitionPanelView -> PrebattleAmmunitionPanelView (INHERITS, line 7)

## Function and method calls

- Comp7CorePrebattleAmmunitionPanelView.createToolTip -> SimpleToolTipWindow (line 16)
- Comp7CorePrebattleAmmunitionPanelView.createToolTip -> self.getParentWindow (line 16)
- Comp7CorePrebattleAmmunitionPanelView.createToolTip -> window.load (line 18)
- Comp7CorePrebattleAmmunitionPanelView.createToolTip -> window.move (line 19)
- Comp7CorePrebattleAmmunitionPanelView.createToolTip -> super().createToolTip (line 21)
- Comp7CorePrebattleAmmunitionPanelView.createToolTip -> super (line 21)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle -> super().updateViewVehicle (line 24)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle -> super (line 24)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle -> getRoleEquipmentTooltipParts (line 25)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle -> self.viewModel.transaction (line 28)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle -> tx.roleSkillSlot.setRoleSkill (line 29)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle -> tx.roleSkillSlot.setTooltipHeader (line 30)
- Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle -> tx.roleSkillSlot.setTooltipBody (line 31)

## Attribute access

- event.contentID [LOAD] (line 15)
- self.getParentWindow [LOAD] (line 16)
- window.load [LOAD] (line 18)
- window.move [LOAD] (line 19)
- event.mouse.positionX [LOAD] (line 19)
- event.mouse [LOAD] (line 19)
- event.mouse.positionY [LOAD] (line 19)
- event.mouse [LOAD] (line 19)
- super().createToolTip [LOAD] (line 21)
- super().updateViewVehicle [LOAD] (line 24)
- self._modeController [LOAD] (line 25)
- self.viewModel.transaction [LOAD] (line 28)
- self.viewModel [LOAD] (line 28)
- tx.roleSkillSlot.setRoleSkill [LOAD] (line 29)
- tx.roleSkillSlot [LOAD] (line 29)
- roleSkill.name [LOAD] (line 29)
- tx.roleSkillSlot.setTooltipHeader [LOAD] (line 30)
- tx.roleSkillSlot [LOAD] (line 30)
- roleSkill.userString [LOAD] (line 30)
- tx.roleSkillSlot.setTooltipBody [LOAD] (line 31)
- tx.roleSkillSlot [LOAD] (line 31)

## Control flow and exception handling

- RAISE in Comp7CorePrebattleAmmunitionPanelView._modeController (line 12)
- IF in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 15)
- IF in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 17)
- RETURN in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 20)
- RETURN in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 21)
- IF in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 26)
- RETURN in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 27)
- WITH in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 28)

## Name references

- NotImplementedError in Comp7CorePrebattleAmmunitionPanelView._modeController (line 12)
- event in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 15)
- _R_SIMPLE_TOOLTIPS in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 15)
- SimpleToolTipWindow in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 16)
- event in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 16)
- self in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 16)
- window in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 17)
- None in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 17)
- window in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 18)
- window in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 19)
- event in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 19)
- event in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 19)
- window in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 20)
- super in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 21)
- Comp7CorePrebattleAmmunitionPanelView in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 21)
- self in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 21)
- event in Comp7CorePrebattleAmmunitionPanelView.createToolTip (line 21)
- super in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 24)
- Comp7CorePrebattleAmmunitionPanelView in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 24)
- self in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 24)
- vehicle in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 24)
- fullUpdate in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 24)
- getRoleEquipmentTooltipParts in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 25)
- vehicle in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 25)
- self in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 25)
- roleSkill in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 26)
- self in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 28)
- tx in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 29)
- roleSkill in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 29)
- tx in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 30)
- roleSkill in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 30)
- tx in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 31)
- body in Comp7CorePrebattleAmmunitionPanelView.updateViewVehicle (line 31)
