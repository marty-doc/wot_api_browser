# Static script analysis

- Source: scripts/common/Lib/curses/wrapper.py
- Source type: loose
- Package: 
- SHA-1: 2560fa6678fd20caa7679e6b58bd796eaed59f2f
- Status: **SOURCE_PARSED**
- Module: wrapper

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- wrapper — function (line 4)
  - Arguments: func
- wrapper.stdscr — assignment (line 6)

## Imports and inheritance

- wrapper -> curses (IMPORTS, line 2)

## Function and method calls

- wrapper -> curses.initscr (line 6)
- wrapper -> curses.noecho (line 7)
- wrapper -> curses.cbreak (line 8)
- wrapper -> stdscr.keypad (line 9)
- wrapper -> curses.start_color (line 11)
- wrapper -> func (line 15)
- wrapper -> locals (line 17)
- wrapper -> stdscr.keypad (line 18)
- wrapper -> curses.echo (line 19)
- wrapper -> curses.nocbreak (line 20)
- wrapper -> curses.endwin (line 21)

## Attribute access

- curses.initscr [LOAD] (line 6)
- curses.noecho [LOAD] (line 7)
- curses.cbreak [LOAD] (line 8)
- stdscr.keypad [LOAD] (line 9)
- curses.start_color [LOAD] (line 11)
- stdscr.keypad [LOAD] (line 18)
- curses.echo [LOAD] (line 19)
- curses.nocbreak [LOAD] (line 20)
- curses.endwin [LOAD] (line 21)

## Control flow and exception handling

- TRY_FINALLY in wrapper (line 5)
- TRY_EXCEPT in wrapper (line 10)
- EXCEPT in wrapper (line 12)
- RETURN in wrapper (line 15)
- IF in wrapper (line 17)

## Name references

- curses in wrapper (line 6)
- curses in wrapper (line 7)
- curses in wrapper (line 8)
- stdscr in wrapper (line 9)
- curses in wrapper (line 11)
- func in wrapper (line 15)
- stdscr in wrapper (line 15)
- args in wrapper (line 15)
- kwds in wrapper (line 15)
- locals in wrapper (line 17)
- stdscr in wrapper (line 18)
- curses in wrapper (line 19)
- curses in wrapper (line 20)
- curses in wrapper (line 21)
