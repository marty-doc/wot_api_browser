# Static script analysis

- Source: scripts/client/gui/shared/tooltips/crew_book.py
- Source type: loose
- Package: 
- SHA-1: 488d00531876160d8dc7465fddeae91f8f2ab7a7
- Status: **SOURCE_PARSED**
- Module: crew_book

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CrewBookTooltipDataBlock — class (line 7)
  - Bases: BlocksTooltipData
- CrewBookTooltipDataBlock.__init__ — method (line 9)
  - Arguments: self; context
- CrewBookTooltipDataBlock._packBlocks — method (line 14)
  - Arguments: self
- CrewBookTooltipDataBlock._packBlocks.items — assignment (line 15)
- CrewBookTooltipDataBlock._packBlocks.item — assignment (line 16)
- CrewBookTooltipDataBlock._packBlocks.block — assignment (line 17)

## Imports and inheritance

- crew_book -> __future__ (IMPORTS, line 2)
- crew_book -> gui.shared.formatters (IMPORTS, line 3)
- crew_book -> gui.shared.tooltips (IMPORTS, line 4)
- crew_book -> gui.shared.tooltips.common (IMPORTS, line 5)
- crew_book.CrewBookTooltipDataBlock -> BlocksTooltipData (INHERITS, line 7)

## Function and method calls

- CrewBookTooltipDataBlock.__init__ -> super().__init__ (line 10)
- CrewBookTooltipDataBlock.__init__ -> super (line 10)
- CrewBookTooltipDataBlock.__init__ -> self._setContentMargin (line 11)
- CrewBookTooltipDataBlock.__init__ -> self._setWidth (line 12)
- CrewBookTooltipDataBlock._packBlocks -> super()._packBlocks (line 15)
- CrewBookTooltipDataBlock._packBlocks -> super (line 15)
- CrewBookTooltipDataBlock._packBlocks -> self.context.buildItem (line 16)
- CrewBookTooltipDataBlock._packBlocks -> block.append (line 18)
- CrewBookTooltipDataBlock._packBlocks -> formatters.packTextBlockData (line 18)
- CrewBookTooltipDataBlock._packBlocks -> text_styles.highTitle (line 18)
- CrewBookTooltipDataBlock._packBlocks -> block.append (line 19)
- CrewBookTooltipDataBlock._packBlocks -> formatters.packTextBlockData (line 19)
- CrewBookTooltipDataBlock._packBlocks -> text_styles.main (line 19)
- CrewBookTooltipDataBlock._packBlocks -> items.append (line 20)
- CrewBookTooltipDataBlock._packBlocks -> formatters.packBuildUpBlockData (line 20)

## Attribute access

- super().__init__ [LOAD] (line 10)
- TOOLTIP_TYPE.CREW_BOOK [LOAD] (line 10)
- self._setContentMargin [LOAD] (line 11)
- self._setWidth [LOAD] (line 12)
- super()._packBlocks [LOAD] (line 15)
- self.context.buildItem [LOAD] (line 16)
- self.context [LOAD] (line 16)
- block.append [LOAD] (line 18)
- formatters.packTextBlockData [LOAD] (line 18)
- text_styles.highTitle [LOAD] (line 18)
- item.userName [LOAD] (line 18)
- block.append [LOAD] (line 19)
- formatters.packTextBlockData [LOAD] (line 19)
- text_styles.main [LOAD] (line 19)
- item.fullDescription [LOAD] (line 19)
- items.append [LOAD] (line 20)
- formatters.packBuildUpBlockData [LOAD] (line 20)

## Control flow and exception handling

- RETURN in CrewBookTooltipDataBlock._packBlocks (line 21)

## Name references

- super in CrewBookTooltipDataBlock.__init__ (line 10)
- CrewBookTooltipDataBlock in CrewBookTooltipDataBlock.__init__ (line 10)
- self in CrewBookTooltipDataBlock.__init__ (line 10)
- context in CrewBookTooltipDataBlock.__init__ (line 10)
- TOOLTIP_TYPE in CrewBookTooltipDataBlock.__init__ (line 10)
- self in CrewBookTooltipDataBlock.__init__ (line 11)
- self in CrewBookTooltipDataBlock.__init__ (line 12)
- super in CrewBookTooltipDataBlock._packBlocks (line 15)
- CrewBookTooltipDataBlock in CrewBookTooltipDataBlock._packBlocks (line 15)
- self in CrewBookTooltipDataBlock._packBlocks (line 15)
- self in CrewBookTooltipDataBlock._packBlocks (line 16)
- args in CrewBookTooltipDataBlock._packBlocks (line 16)
- kwargs in CrewBookTooltipDataBlock._packBlocks (line 16)
- block in CrewBookTooltipDataBlock._packBlocks (line 18)
- formatters in CrewBookTooltipDataBlock._packBlocks (line 18)
- text_styles in CrewBookTooltipDataBlock._packBlocks (line 18)
- item in CrewBookTooltipDataBlock._packBlocks (line 18)
- block in CrewBookTooltipDataBlock._packBlocks (line 19)
- formatters in CrewBookTooltipDataBlock._packBlocks (line 19)
- text_styles in CrewBookTooltipDataBlock._packBlocks (line 19)
- item in CrewBookTooltipDataBlock._packBlocks (line 19)
- items in CrewBookTooltipDataBlock._packBlocks (line 20)
- formatters in CrewBookTooltipDataBlock._packBlocks (line 20)
- block in CrewBookTooltipDataBlock._packBlocks (line 20)
- items in CrewBookTooltipDataBlock._packBlocks (line 21)
