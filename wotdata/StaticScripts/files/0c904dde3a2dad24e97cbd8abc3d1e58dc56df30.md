# Static script analysis

- Source: scripts/client/gui/impl/lobby/crew/tooltips/crew_book_mouse_tooltip.pyc
- Source type: loose
- Package: 
- SHA-1: ad8ca3b50ed4a2ce73899a39bfc296a15a0a382a
- Status: **BYTECODE_DECOMPILED**
- Module: crew_book_mouse_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CrewBookMouseTooltip — class (line 6)
  - Bases: ViewImpl
- CrewBookMouseTooltip.__init__ — method (line 8)
  - Arguments: self
- CrewBookMouseTooltip.__init__.settings — assignment (line 9)

## Imports and inheritance

- crew_book_mouse_tooltip -> frameworks.wulf (IMPORTS, line 2)
- crew_book_mouse_tooltip -> gui.impl.gen (IMPORTS, line 3)
- crew_book_mouse_tooltip -> gui.impl.pub (IMPORTS, line 4)
- crew_book_mouse_tooltip.CrewBookMouseTooltip -> ViewImpl (INHERITS, line 6)

## Function and method calls

- CrewBookMouseTooltip.__init__ -> ViewSettings (line 9)
- CrewBookMouseTooltip.__init__ -> R.views.lobby.crew.tooltips.CrewBookMouseTooltip (line 9)
- CrewBookMouseTooltip.__init__ -> ViewModel (line 9)
- CrewBookMouseTooltip.__init__ -> super().__init__ (line 10)
- CrewBookMouseTooltip.__init__ -> super (line 10)

## Attribute access

- R.views.lobby.crew.tooltips.CrewBookMouseTooltip [LOAD] (line 9)
- R.views.lobby.crew.tooltips [LOAD] (line 9)
- R.views.lobby.crew [LOAD] (line 9)
- R.views.lobby [LOAD] (line 9)
- R.views [LOAD] (line 9)
- super().__init__ [LOAD] (line 10)

## Control flow and exception handling


## Name references

- ViewSettings in CrewBookMouseTooltip.__init__ (line 9)
- R in CrewBookMouseTooltip.__init__ (line 9)
- ViewModel in CrewBookMouseTooltip.__init__ (line 9)
- super in CrewBookMouseTooltip.__init__ (line 10)
- CrewBookMouseTooltip in CrewBookMouseTooltip.__init__ (line 10)
- self in CrewBookMouseTooltip.__init__ (line 10)
- settings in CrewBookMouseTooltip.__init__ (line 10)
