# Static script analysis

- Source: scripts/common/Lib/json/tests/test_tool.pyc
- Source type: loose
- Package: 
- SHA-1: 95ed9fe475825e13f507ae01982b60626abdf978
- Status: **BYTECODE_DECOMPILED**
- Module: test_tool

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TestTool — class (line 10)
  - Bases: unittest.TestCase
- TestTool.data — assignment (line 11)
- TestTool.expect — assignment (line 12)
- TestTool.test_stdin_stdout — method (line 14)
  - Arguments: self
- TestTool.test_stdin_stdout.proc — assignment (line 15)
- TestTool._create_infile — method (line 21)
  - Arguments: self
- TestTool._create_infile.infile — assignment (line 22)
- TestTool.test_infile_stdout — method (line 28)
  - Arguments: self
- TestTool.test_infile_stdout.infile — assignment (line 29)
- TestTool.test_infile_outfile — method (line 34)
  - Arguments: self
- TestTool.test_infile_outfile.infile — assignment (line 35)
- TestTool.test_infile_outfile.outfile — assignment (line 36)

## Imports and inheritance

- test_tool -> os (IMPORTS, line 2)
- test_tool -> sys (IMPORTS, line 3)
- test_tool -> textwrap (IMPORTS, line 4)
- test_tool -> unittest (IMPORTS, line 5)
- test_tool -> subprocess (IMPORTS, line 6)
- test_tool -> test (IMPORTS, line 7)
- test_tool -> test.script_helper (IMPORTS, line 8)
- test_tool.TestTool -> unittest.TestCase (INHERITS, line 10)

## Function and method calls

- TestTool -> textwrap.dedent (line 12)
- TestTool.test_stdin_stdout -> subprocess.Popen (line 15)
- TestTool.test_stdin_stdout -> proc.communicate (line 16)
- TestTool.test_stdin_stdout -> self.data.encode (line 16)
- TestTool.test_stdin_stdout -> self.assertEqual (line 17)
- TestTool.test_stdin_stdout -> out.splitlines (line 17)
- TestTool.test_stdin_stdout -> self.expect.encode().splitlines (line 17)
- TestTool.test_stdin_stdout -> self.expect.encode (line 17)
- TestTool.test_stdin_stdout -> self.assertEqual (line 18)
- TestTool._create_infile -> open (line 23)
- TestTool._create_infile -> self.addCleanup (line 24)
- TestTool._create_infile -> fp.write (line 25)
- TestTool.test_infile_stdout -> self._create_infile (line 29)
- TestTool.test_infile_stdout -> assert_python_ok (line 30)
- TestTool.test_infile_stdout -> self.assertEqual (line 31)
- TestTool.test_infile_stdout -> out.splitlines (line 31)
- TestTool.test_infile_stdout -> self.expect.encode().splitlines (line 31)
- TestTool.test_infile_stdout -> self.expect.encode (line 31)
- TestTool.test_infile_stdout -> self.assertEqual (line 32)
- TestTool.test_infile_outfile -> self._create_infile (line 35)
- TestTool.test_infile_outfile -> assert_python_ok (line 37)
- TestTool.test_infile_outfile -> self.addCleanup (line 38)
- TestTool.test_infile_outfile -> open (line 39)
- TestTool.test_infile_outfile -> self.assertEqual (line 40)
- TestTool.test_infile_outfile -> fp.read (line 40)
- TestTool.test_infile_outfile -> self.assertEqual (line 41)
- TestTool.test_infile_outfile -> self.assertEqual (line 42)

## Attribute access

- textwrap.dedent [LOAD] (line 12)
- subprocess.Popen [LOAD] (line 15)
- sys.executable [LOAD] (line 15)
- subprocess.PIPE [LOAD] (line 15)
- subprocess.PIPE [LOAD] (line 15)
- proc.communicate [LOAD] (line 16)
- self.data.encode [LOAD] (line 16)
- self.data [LOAD] (line 16)
- self.assertEqual [LOAD] (line 17)
- out.splitlines [LOAD] (line 17)
- self.expect.encode().splitlines [LOAD] (line 17)
- self.expect.encode [LOAD] (line 17)
- self.expect [LOAD] (line 17)
- self.assertEqual [LOAD] (line 18)
- test_support.TESTFN [LOAD] (line 22)
- self.addCleanup [LOAD] (line 24)
- os.remove [LOAD] (line 24)
- fp.write [LOAD] (line 25)
- self.data [LOAD] (line 25)
- self._create_infile [LOAD] (line 29)
- self.assertEqual [LOAD] (line 31)
- out.splitlines [LOAD] (line 31)
- self.expect.encode().splitlines [LOAD] (line 31)
- self.expect.encode [LOAD] (line 31)
- self.expect [LOAD] (line 31)
- self.assertEqual [LOAD] (line 32)
- self._create_infile [LOAD] (line 35)
- test_support.TESTFN [LOAD] (line 36)
- self.addCleanup [LOAD] (line 38)
- os.remove [LOAD] (line 38)
- self.assertEqual [LOAD] (line 40)
- fp.read [LOAD] (line 40)
- self.expect [LOAD] (line 40)
- self.assertEqual [LOAD] (line 41)
- self.assertEqual [LOAD] (line 42)

## Control flow and exception handling

- RETURN in TestTool.test_stdin_stdout (line 19)
- WITH in TestTool._create_infile (line 23)
- RETURN in TestTool._create_infile (line 26)
- WITH in TestTool.test_infile_outfile (line 39)

## Name references

- textwrap in TestTool (line 12)
- subprocess in TestTool.test_stdin_stdout (line 15)
- sys in TestTool.test_stdin_stdout (line 15)
- subprocess in TestTool.test_stdin_stdout (line 15)
- subprocess in TestTool.test_stdin_stdout (line 15)
- proc in TestTool.test_stdin_stdout (line 16)
- self in TestTool.test_stdin_stdout (line 16)
- self in TestTool.test_stdin_stdout (line 17)
- out in TestTool.test_stdin_stdout (line 17)
- self in TestTool.test_stdin_stdout (line 17)
- self in TestTool.test_stdin_stdout (line 18)
- err in TestTool.test_stdin_stdout (line 18)
- None in TestTool.test_stdin_stdout (line 18)
- test_support in TestTool._create_infile (line 22)
- open in TestTool._create_infile (line 23)
- infile in TestTool._create_infile (line 23)
- self in TestTool._create_infile (line 24)
- os in TestTool._create_infile (line 24)
- infile in TestTool._create_infile (line 24)
- fp in TestTool._create_infile (line 25)
- self in TestTool._create_infile (line 25)
- infile in TestTool._create_infile (line 26)
- self in TestTool.test_infile_stdout (line 29)
- assert_python_ok in TestTool.test_infile_stdout (line 30)
- infile in TestTool.test_infile_stdout (line 30)
- self in TestTool.test_infile_stdout (line 31)
- out in TestTool.test_infile_stdout (line 31)
- self in TestTool.test_infile_stdout (line 31)
- self in TestTool.test_infile_stdout (line 32)
- err in TestTool.test_infile_stdout (line 32)
- self in TestTool.test_infile_outfile (line 35)
- test_support in TestTool.test_infile_outfile (line 36)
- assert_python_ok in TestTool.test_infile_outfile (line 37)
- infile in TestTool.test_infile_outfile (line 37)
- outfile in TestTool.test_infile_outfile (line 37)
- self in TestTool.test_infile_outfile (line 38)
- os in TestTool.test_infile_outfile (line 38)
- outfile in TestTool.test_infile_outfile (line 38)
- open in TestTool.test_infile_outfile (line 39)
- outfile in TestTool.test_infile_outfile (line 39)
- self in TestTool.test_infile_outfile (line 40)
- fp in TestTool.test_infile_outfile (line 40)
- self in TestTool.test_infile_outfile (line 40)
- self in TestTool.test_infile_outfile (line 41)
- out in TestTool.test_infile_outfile (line 41)
- self in TestTool.test_infile_outfile (line 42)
- err in TestTool.test_infile_outfile (line 42)
