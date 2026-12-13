# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/submodels/multiple_boxes_rewards.py
- Source type: loose
- Package: 
- SHA-1: 6cb2cc527dda37db253d08a47d80bc3d2d5e28f1
- Status: **SOURCE_PARSED**
- Module: multiple_boxes_rewards

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MultipleBoxesRewards — class (line 7)
  - Bases: BaseMultipleBoxesRewards
- MultipleBoxesRewards._getBonusPacker — method (line 9)
  - Arguments: self
- MultipleBoxesRewards.createToolTipContent — method (line 12)
  - Arguments: self; event; contentID
  - Decorators: Call(func=Name(id='createHOTooltipContentDecorator', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)

## Imports and inheritance

- multiple_boxes_rewards -> __future__ (IMPORTS, line 2)
- multiple_boxes_rewards -> gui.impl.lobby.lootbox_system.base.submodels.multiple_boxes_rewards (IMPORTS, line 3)
- multiple_boxes_rewards -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers (IMPORTS, line 4)
- multiple_boxes_rewards -> holiday_ops.gui.impl.lobby.lootbox_system.decorators (IMPORTS, line 5)
- multiple_boxes_rewards.MultipleBoxesRewards -> BaseMultipleBoxesRewards (INHERITS, line 7)

## Function and method calls

- MultipleBoxesRewards._getBonusPacker -> getHolidayOpsLootBoxesBonusPacker (line 10)
- MultipleBoxesRewards.createToolTipContent -> super().createToolTipContent (line 14)
- MultipleBoxesRewards.createToolTipContent -> super (line 14)

## Attribute access

- self.__eventName [LOAD] (line 10)
- super().createToolTipContent [LOAD] (line 14)

## Control flow and exception handling

- RETURN in MultipleBoxesRewards._getBonusPacker (line 10)
- RETURN in MultipleBoxesRewards.createToolTipContent (line 14)

## Name references

- getHolidayOpsLootBoxesBonusPacker in MultipleBoxesRewards._getBonusPacker (line 10)
- self in MultipleBoxesRewards._getBonusPacker (line 10)
- super in MultipleBoxesRewards.createToolTipContent (line 14)
- MultipleBoxesRewards in MultipleBoxesRewards.createToolTipContent (line 14)
- self in MultipleBoxesRewards.createToolTipContent (line 14)
- event in MultipleBoxesRewards.createToolTipContent (line 14)
- contentID in MultipleBoxesRewards.createToolTipContent (line 14)
