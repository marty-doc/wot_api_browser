# platform runtime API

- Module: platform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:21Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### platform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "DEV_NULL", 
    "_abspath", 
    "_architecture_split", 
    "_bcd2str", 
    "_default_architecture", 
    "_dist_try_harder", 
    "_follow_symlinks", 
    "_ironpython26_sys_version_parser", 
    "_ironpython_sys_version_parser", 
    "_java_getprop", 
    "_libc_search", 
    "_lsb_release_version", 
    "_mac_ver_gestalt", 
    "_mac_ver_lookup", 
    "_mac_ver_xml", 
    "_node", 
    "_norm_version", 
    "_parse_release_file", 
    "_platform", 
    "_platform_cache", 
    "_popen", 
    "_pypy_sys_version_parser", 
    "_release_filename", 
    "_release_version", 
    "_supported_dists", 
    "_sys_version", 
    "_sys_version_cache", 
    "_sys_version_parser", 
    "_syscmd_file", 
    "_syscmd_uname", 
    "_syscmd_ver", 
    "_uname_cache", 
    "_ver_output", 
    "_win32_getvalue", 
    "architecture", 
    "dist", 
    "java_ver", 
    "libc_ver", 
    "linux_distribution", 
    "mac_ver", 
    "machine", 
    "node", 
    "os", 
    "platform", 
    "popen", 
    "processor", 
    "python_branch", 
    "python_build", 
    "python_compiler", 
    "python_implementation", 
    "python_revision", 
    "python_version", 
    "python_version_tuple", 
    "re", 
    "release", 
    "string", 
    "sys", 
    "system", 
    "system_alias", 
    "uname", 
    "version", 
    "win32_ver"
  ]
}

### platform.DEV_NULL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### platform._abspath

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/ntpath.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._architecture_split

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

split(string[, maxsplit = 0])  --> list.
    Split string by the occurrences of pattern.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "split(string[, maxsplit = 0])  --> list.\n    Split string by the occurrences of pattern.", 
    "kind": "native_callable"
  }
}

### platform._bcd2str

- Kind: function
- Signature: (bcd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bcd"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._dist_try_harder

- Kind: function
- Signature: (distname, version, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "distname", 
      "version", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._follow_symlinks

- Kind: function
- Signature: (filepath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filepath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._java_getprop

- Kind: function
- Signature: (name, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._mac_ver_gestalt

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._mac_ver_lookup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "selectors", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._mac_ver_xml

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._node

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._norm_version

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "version", 
      "build"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._parse_release_file

- Kind: function
- Signature: (firstline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "firstline"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._platform

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### platform._popen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "bufsize", 
    "close", 
    "mode", 
    "pipe", 
    "read", 
    "readlines", 
    "tmpfile"
  ], 
  "bases": []
}

### platform._popen.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "platform._popen", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "remove", 
      "error"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._popen.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "platform._popen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._popen.readlines

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "platform._popen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._sys_version

- Kind: function
- Signature: (sys_version=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sys_version"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._syscmd_file

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "target", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._syscmd_uname

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "option", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._syscmd_ver

- Kind: function
- Signature: (system=, release=, version=, supported_platforms=('win32', 'win16', 'dos', 'os2'))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "system", 
      "release", 
      "version", 
      "supported_platforms"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform._win32_getvalue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.architecture

- Kind: function
- Signature: (executable=D:\Denis\World_of_Tanks_EU\win64\WorldOfTanks.exe, bits=, linkage=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "executable", 
      "bits", 
      "linkage"
    ], 
    "code_flags": 67, 
    "defaults": [
      "D:\\Denis\\World_of_Tanks_EU\\win64\\WorldOfTanks.exe", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.dist

- Kind: function
- Signature: (distname=, version=, id=, supported_dists=('SuSE', 'debian', 'fedora', 'redhat', 'centos', 'mandrake', 'mandriva', 'rocks')
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "distname", 
      "version", 
      "id", 
      "supported_dists"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.java_ver

- Kind: function
- Signature: (release=, vendor=, vminfo=('', '', ''), osinfo=('', '', ''))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "release", 
      "vendor", 
      "vminfo", 
      "osinfo"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.libc_ver

- Kind: function
- Signature: (executable=D:\Denis\World_of_Tanks_EU\win64\WorldOfTanks.exe, lib=, version=, chunksize=2048)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "executable", 
      "lib", 
      "version", 
      "chunksize"
    ], 
    "code_flags": 67, 
    "defaults": [
      "D:\\Denis\\World_of_Tanks_EU\\win64\\WorldOfTanks.exe", 
      "", 
      "", 
      "2048"
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.linux_distribution

- Kind: function
- Signature: (distname=, version=, id=, supported_dists=('SuSE', 'debian', 'fedora', 'redhat', 'centos', 'mandrake', 'mandriva', 'rocks', full_distribution_name=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "distname", 
      "version", 
      "id", 
      "supported_dists", 
      "full_distribution_name"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "<default:__builtin__.tuple>", 
      "1"
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.mac_ver

- Kind: function
- Signature: (release=, versioninfo=('', '', ''), machine=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "release", 
      "versioninfo", 
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.tuple>", 
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.machine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.node

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.platform

- Kind: function
- Signature: (aliased=0, terse=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "aliased", 
      "terse"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.popen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cmd", 
      "mode", 
      "bufsize"
    ], 
    "code_flags": 67, 
    "defaults": [
      "r", 
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.processor

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.python_branch

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.python_build

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.python_compiler

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.python_implementation

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.python_revision

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.python_version

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.python_version_tuple

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.release

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.system

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.system_alias

- Kind: function
- Signature: (system, release, version)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "system", 
      "release", 
      "version"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.uname

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.version

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### platform.win32_ver

- Kind: function
- Signature: (release=, version=, csd=, ptype=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "release", 
      "version", 
      "csd", 
      "ptype"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/platform.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- platform._popen — DECLARES_METHOD → platform._popen.close (Runtime class dictionary)
- platform._popen — DECLARES_METHOD → platform._popen.read (Runtime class dictionary)
- platform._popen — DECLARES_METHOD → platform._popen.readlines (Runtime class dictionary)
- platform — IMPORTS → os (Runtime module namespace reference)
- platform — IMPORTS → re (Runtime module namespace reference)
- platform — IMPORTS → string (Runtime module namespace reference)
- platform — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:21Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 7 relationships.
