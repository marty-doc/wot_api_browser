# Static script analysis

- Source: scripts/client/comp7_core/gui/battle_results/components/shared.pyc
- Source type: loose
- Package: 
- SHA-1: 4cd65f3eedfdab74f6c9aca52dd29e4d62c0e21a
- Status: **BYTECODE_DECOMPILED**
- Module: shared

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7CoreSortingBlock — class (line 6)
  - Bases: SortingBlock
- Comp7CoreSortingBlock.__slots__ — assignment (line 7)
- Comp7CoreSortingBlock.__init__ — method (line 9)
  - Arguments: self; meta; field
  - Defaults: Name(id='None', ctx=Load()); Str(s='')

## Imports and inheritance

- shared -> __future__ (IMPORTS, line 2)
- shared -> account_helpers.AccountSettings (IMPORTS, line 3)
- shared -> gui.battle_results.components.shared (IMPORTS, line 4)
- shared.Comp7CoreSortingBlock -> SortingBlock (INHERITS, line 6)

## Function and method calls

- Comp7CoreSortingBlock.__init__ -> super().__init__ (line 10)
- Comp7CoreSortingBlock.__init__ -> super (line 10)

## Attribute access

- super().__init__ [LOAD] (line 10)

## Control flow and exception handling


## Name references

- super in Comp7CoreSortingBlock.__init__ (line 10)
- Comp7CoreSortingBlock in Comp7CoreSortingBlock.__init__ (line 10)
- self in Comp7CoreSortingBlock.__init__ (line 10)
- STATS_COMP7_SORTING in Comp7CoreSortingBlock.__init__ (line 10)
- meta in Comp7CoreSortingBlock.__init__ (line 10)
- field in Comp7CoreSortingBlock.__init__ (line 10)
- path in Comp7CoreSortingBlock.__init__ (line 10)
