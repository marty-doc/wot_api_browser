# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_gift_machine_token_tooltip.pyc
- Source type: loose
- Package: 
- SHA-1: b6cf2fe180c982bd1ec0c634718626a494b84659
- Status: **BYTECODE_DECOMPILED**
- Module: ny_gift_machine_token_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- NyGiftMachineTokenTooltip — class (line 10)
  - Bases: ViewImpl
- NyGiftMachineTokenTooltip.__slots__ — assignment (line 11)
- NyGiftMachineTokenTooltip.__init__ — method (line 13)
  - Arguments: self
- NyGiftMachineTokenTooltip.__init__.settings — assignment (line 14)
- NyGiftMachineTokenTooltip.viewModel — property (line 20)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- NyGiftMachineTokenTooltip._initialize — method (line 24)
  - Arguments: self
- NyGiftMachineTokenTooltip._initialize._hoController — assignment (line 26)

## Imports and inheritance

- ny_gift_machine_token_tooltip -> __future__ (IMPORTS, line 2)
- ny_gift_machine_token_tooltip -> frameworks.wulf (IMPORTS, line 3)
- ny_gift_machine_token_tooltip -> gui.impl.gen (IMPORTS, line 4)
- ny_gift_machine_token_tooltip -> gui.impl.pub (IMPORTS, line 5)
- ny_gift_machine_token_tooltip -> helpers (IMPORTS, line 6)
- ny_gift_machine_token_tooltip -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_gift_machine_token_tooltip_model (IMPORTS, line 7)
- ny_gift_machine_token_tooltip -> holiday_ops.skeletons.game_control (IMPORTS, line 8)
- ny_gift_machine_token_tooltip.NyGiftMachineTokenTooltip -> ViewImpl (INHERITS, line 10)

## Function and method calls

- NyGiftMachineTokenTooltip.__init__ -> ViewSettings (line 14)
- NyGiftMachineTokenTooltip.__init__ -> R.views.holiday_ops.mono.holiday_ops.tooltips.ho_gift_machine_token_tooltip (line 14)
- NyGiftMachineTokenTooltip.__init__ -> HoGiftMachineTokenTooltipModel (line 15)
- NyGiftMachineTokenTooltip.__init__ -> super().__init__ (line 18)
- NyGiftMachineTokenTooltip.__init__ -> super (line 18)
- NyGiftMachineTokenTooltip.viewModel -> super().getViewModel (line 22)
- NyGiftMachineTokenTooltip.viewModel -> super (line 22)
- NyGiftMachineTokenTooltip._initialize -> super()._initialize (line 25)
- NyGiftMachineTokenTooltip._initialize -> super (line 25)
- NyGiftMachineTokenTooltip._initialize -> dependency.instance (line 26)
- NyGiftMachineTokenTooltip._initialize -> self.viewModel.transaction (line 27)
- NyGiftMachineTokenTooltip._initialize -> tx.setTokenCount (line 28)
- NyGiftMachineTokenTooltip._initialize -> _hoController.currencies.getCoinsCount (line 28)

## Attribute access

- R.views.holiday_ops.mono.holiday_ops.tooltips.ho_gift_machine_token_tooltip [LOAD] (line 14)
- R.views.holiday_ops.mono.holiday_ops.tooltips [LOAD] (line 14)
- R.views.holiday_ops.mono.holiday_ops [LOAD] (line 14)
- R.views.holiday_ops.mono [LOAD] (line 14)
- R.views.holiday_ops [LOAD] (line 14)
- R.views [LOAD] (line 14)
- settings.model [STORE] (line 15)
- settings.args [STORE] (line 16)
- settings.kwargs [STORE] (line 17)
- super().__init__ [LOAD] (line 18)
- super().getViewModel [LOAD] (line 22)
- super()._initialize [LOAD] (line 25)
- dependency.instance [LOAD] (line 26)
- self.viewModel.transaction [LOAD] (line 27)
- self.viewModel [LOAD] (line 27)
- tx.setTokenCount [LOAD] (line 28)
- _hoController.currencies.getCoinsCount [LOAD] (line 28)
- _hoController.currencies [LOAD] (line 28)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in NyGiftMachineTokenTooltip.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in NyGiftMachineTokenTooltip.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in NyGiftMachineTokenTooltip.__init__ (line 17)
- RETURN in NyGiftMachineTokenTooltip.viewModel (line 22)
- WITH in NyGiftMachineTokenTooltip._initialize (line 27)

## Name references

- ViewSettings in NyGiftMachineTokenTooltip.__init__ (line 14)
- R in NyGiftMachineTokenTooltip.__init__ (line 14)
- settings in NyGiftMachineTokenTooltip.__init__ (line 15)
- HoGiftMachineTokenTooltipModel in NyGiftMachineTokenTooltip.__init__ (line 15)
- settings in NyGiftMachineTokenTooltip.__init__ (line 16)
- args in NyGiftMachineTokenTooltip.__init__ (line 16)
- settings in NyGiftMachineTokenTooltip.__init__ (line 17)
- kwargs in NyGiftMachineTokenTooltip.__init__ (line 17)
- super in NyGiftMachineTokenTooltip.__init__ (line 18)
- NyGiftMachineTokenTooltip in NyGiftMachineTokenTooltip.__init__ (line 18)
- self in NyGiftMachineTokenTooltip.__init__ (line 18)
- settings in NyGiftMachineTokenTooltip.__init__ (line 18)
- super in NyGiftMachineTokenTooltip.viewModel (line 22)
- NyGiftMachineTokenTooltip in NyGiftMachineTokenTooltip.viewModel (line 22)
- self in NyGiftMachineTokenTooltip.viewModel (line 22)
- super in NyGiftMachineTokenTooltip._initialize (line 25)
- NyGiftMachineTokenTooltip in NyGiftMachineTokenTooltip._initialize (line 25)
- self in NyGiftMachineTokenTooltip._initialize (line 25)
- dependency in NyGiftMachineTokenTooltip._initialize (line 26)
- IHolidayOpsController in NyGiftMachineTokenTooltip._initialize (line 26)
- self in NyGiftMachineTokenTooltip._initialize (line 27)
- tx in NyGiftMachineTokenTooltip._initialize (line 28)
- _hoController in NyGiftMachineTokenTooltip._initialize (line 28)
