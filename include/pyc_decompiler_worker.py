# -*- coding: utf-8 -*-
from __future__ import print_function

"""Optional static Python 2.7 bytecode decompiler adapter.

Uses uncompyle2, the Python 2.7 decompiler. It never imports or executes the bytecode.
Python 2.7 compatible.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import traceback
import imp


def _json_safe(value):
    """Convert byte strings to Unicode before Python 2 JSON serialization."""
    try:
        if isinstance(value, unicode):
            return value
    except NameError:
        pass
    if isinstance(value, bytes):
        try:
            return value.decode('utf-8', 'replace')
        except Exception:
            return value.decode('latin-1', 'replace')
    if isinstance(value, dict):
        return dict((_json_safe(key), _json_safe(item))
                    for key, item in value.items())
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    return value


def _exception_text(exc):
    try:
        return _json_safe(unicode(exc))
    except NameError:
        return _json_safe(str(exc))
    except Exception:
        return _json_safe(repr(exc))


def _find_uncompyle2():
    """Find the Python 2.7 console script, including extensionless Windows scripts."""
    names = ['uncompyle2.exe', 'uncompyle2', 'uncompyle2-script.py']
    python_dir = os.path.dirname(os.path.abspath(sys.executable))
    folders = os.environ.get('PATH', '').split(os.pathsep)
    folders.extend([
        python_dir,
        os.path.join(python_dir, 'Scripts'),
        os.path.join(sys.prefix, 'Scripts'),
        os.path.join(getattr(sys, 'exec_prefix', sys.prefix), 'Scripts')
    ])
    configured = os.environ.get('UNCOMPYLE2', '').strip().strip('\\\"')
    if configured and os.path.isfile(configured):
        return os.path.abspath(configured)
    seen = set()
    for folder in folders:
        folder = folder.strip('" ')
        if not folder:
            continue
        folder = os.path.abspath(folder)
        if folder in seen:
            continue
        seen.add(folder)
        for name in names:
            path = os.path.join(folder, name)
            if os.path.isfile(path):
                return os.path.abspath(path)
    return None


def _decompiler_command(tool, work_dir, source):
    """Launch Windows .exe wrappers directly and Python console scripts via Python."""
    # uncompyle2 0.13 does not accept --py in every packaged build.
    # Its documented default output extension is .dis; accept both .dis and
    # .py below so different compatible builds can be used.
    args = ['-o', work_dir, source]
    if os.path.splitext(tool)[1].lower() == '.exe':
        return [tool] + args
    return [sys.executable, tool] + args


def run_worker(request):
    source = request.get('input_path')
    destination = request.get('output_path')
    result = {'status': 'error', 'input_path': source,
              'output_path': destination, 'message': '',
              'details': {'interpreter_version': sys.version.replace('\n', ' '),
                          'python_version': sys.version.split()[0]}}
    try:
        if not source or not os.path.isfile(source):
            raise IOError('Input .pyc file does not exist')
        result['details']['source_size'] = os.path.getsize(source)
        if not source.lower().endswith('.pyc'):
            raise ValueError('Only .pyc bytecode is accepted')
        temp_root = request.get('temp_root')
        client_root = request.get('client_root')
        if not temp_root or not client_root:
            raise ValueError('TEMP and client roots are required; original-client bytecode must never be decompiled in place.')
        temp_root = os.path.normcase(os.path.realpath(os.path.abspath(temp_root)))
        client_root = os.path.normcase(os.path.realpath(os.path.abspath(client_root)))
        source_real = os.path.normcase(os.path.realpath(os.path.abspath(source)))
        destination_real = (os.path.normcase(os.path.realpath(os.path.abspath(destination)))
                            if destination else '')
        def _within_temp(path):
            try:
                return os.path.commonpath([temp_root, path]) == temp_root
            except AttributeError:
                return path == temp_root or path.startswith(temp_root.rstrip(os.sep) + os.sep)
        try:
            temp_inside_client = os.path.commonpath([client_root, temp_root]) == client_root
        except AttributeError:
            temp_inside_client = (temp_root == client_root or
                                  temp_root.startswith(client_root.rstrip(os.sep) + os.sep))
        if temp_inside_client:
            raise ValueError('Decompiler TEMP workspace must be outside the original client folder.')
        if not _within_temp(source_real):
            raise ValueError('Decompiler input must be a copied file inside TEMP.')
        if destination_real and not _within_temp(destination_real):
            raise ValueError('Decompiler output must be written inside TEMP.')
        with open(source, 'rb') as stream:
            magic = stream.read(4)
        expected_magic = imp.get_magic()
        if magic != expected_magic:
            result.update({
                'status': 'unsupported',
                'code': 'BYTECODE_MAGIC_MISMATCH',
                'message': 'Bytecode magic %s does not match this Python interpreter magic %s. Use a matching interpreter/decompiler; bytecode was not executed.' % (
                    ''.join('%02x' % ord(item) for item in magic),
                    ''.join('%02x' % ord(item) for item in expected_magic)),
                'details': {'actual_magic': ''.join('%02x' % ord(item) for item in magic),
                            'expected_magic': ''.join('%02x' % ord(item) for item in expected_magic),
                            'interpreter_version': sys.version.replace('\n', ' '),
                            'python_version': sys.version.split()[0],
                            'source_size': os.path.getsize(source)}
            })
            return result
        tool = _find_uncompyle2()
        if not tool:
            result.update({
                'status': 'unsupported',
                'code': 'UNCOMPYLE2_NOT_INSTALLED',
                'message': 'Static Python 2.7 decompilation requires uncompyle2. Install it for the selected Python 2.7 interpreter or set UNCOMPYLE2. Bytecode was not executed.',
                'details': {'source_size': os.path.getsize(source)}
            })
            return result
        if not destination:
            destination = os.path.splitext(source)[0] + '.decompiled.py'
        output_dir = os.path.dirname(os.path.abspath(destination))
        if not os.path.isdir(output_dir):
            os.makedirs(output_dir)
        # Keep decompiler scratch files beside the copied source/output in the
        # project TEMP workspace, never in the game installation.
        work_dir = tempfile.mkdtemp(prefix='wot_pyc_', dir=output_dir)
        command = _decompiler_command(tool, work_dir, source)
        result['details'].update({
            'source_size': os.path.getsize(source),
            'actual_magic': ''.join('%02x' % ord(item) for item in magic),
            'expected_magic': ''.join('%02x' % ord(item) for item in expected_magic),
            'interpreter_version': sys.version.replace('\n', ' '),
            'decompiler': 'uncompyle2', 'decompiler_path': tool,
            'command': repr(command)
        })
        try:
            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            stdout, stderr = process.communicate()
            result['details'].update({
                'return_code': process.returncode,
                'stdout': _json_safe(stdout),
                'stderr': _json_safe(stderr)
            })
            if process.returncode != 0:
                raise RuntimeError('uncompyle2 exited with code %s' % process.returncode)
            source_stem = os.path.splitext(os.path.basename(source))[0]
            candidates = [
                os.path.join(work_dir, source_stem + '.py'),
                os.path.join(work_dir, source_stem + '.dis'),
                os.path.join(work_dir, source_stem + '.pyc_dis')
            ]
            candidate = None
            for path in candidates:
                if os.path.isfile(path):
                    candidate = path
                    break
            if candidate is None:
                files = []
                failed_outputs = []
                accepted_extensions = ('.py', '.dis', '.pyc_dis')
                for root, _dirs, names in os.walk(work_dir):
                    for name in names:
                        full_path = os.path.join(root, name)
                        lower_name = name.lower()
                        if lower_name.endswith(accepted_extensions):
                            files.append(full_path)
                        elif lower_name.endswith('_failed'):
                            failed_outputs.append(full_path)

                # uncompyle2 writes parser diagnostics and any partial output
                # to "<output>_failed" when parsing fails. Its CLI still exits
                # with code 0 in this case, so preserve this information before
                # the scratch directory is removed below.
                if failed_outputs:
                    failed_outputs.sort()
                    diagnostic_parts = []
                    for failed_path in failed_outputs:
                        try:
                            with open(failed_path, 'rb') as stream:
                                diagnostic = stream.read()
                            diagnostic_parts.append(
                                '=== %s ===\n%s' % (
                                    os.path.basename(failed_path),
                                    _json_safe(diagnostic)))
                        except Exception as read_error:
                            diagnostic_parts.append(
                                '=== %s ===\n[Could not read diagnostic: %s]' % (
                                    os.path.basename(failed_path),
                                    _exception_text(read_error)))
                    result['details']['decompiler_failure_artifacts'] = [
                        os.path.basename(item) for item in failed_outputs]
                    result['details']['decompiler_failure_output'] = (
                        '\n\n'.join(diagnostic_parts))[:20000]
                    raise RuntimeError(
                        'uncompyle2 reported a parser/decompilation failure; '
                        'diagnostic captured from %s' % len(failed_outputs) +
                        ' _failed artifact(s)')

                if len(files) != 1:
                    raise RuntimeError(
                        'Decompiler did not produce one unambiguous source output; found %s' %
                        len(files))
                candidate = files[0]
            with open(candidate, 'rb') as stream:
                payload = stream.read()
            if not payload:
                raise RuntimeError('Decompiler output is empty')
            temp = destination + '.building'
            with open(temp, 'wb') as stream:
                stream.write(payload)
                stream.flush()
            if os.path.exists(destination):
                os.remove(destination)
            os.rename(temp, destination)
            result.update({
                'status': 'success', 'code': 'OK',
                'message': 'Bytecode statically decompiled; output was not executed.',
                'output_path': destination
            })
            result['details']['output_size'] = len(payload)
        finally:
            # Keep the caller-owned TEMP input copy on failure, but do not
            # accumulate one random scratch directory per failed decompilation.
            shutil.rmtree(work_dir, ignore_errors=True)
            result.setdefault('details', {})['scratch_directory_cleaned'] = True
    except Exception as exc:
        details = dict(result.get('details', {}))
        details['exception_type'] = exc.__class__.__name__
        details['traceback'] = traceback.format_exc()
        result.update({'status': 'error', 'code': 'DECOMPILATION_FAILED',
                       'message': _exception_text(exc), 'details': _json_safe(details)})
    return result


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ['--stdio']:
        try:
            request = json.loads(sys.stdin.read() or '{}')
        except Exception:
            request = {'operation': 'invalid'}
        result = run_worker(request)
        sys.stdout.write(json.dumps(_json_safe(result), ensure_ascii=True) + '\n')
        return 0 if result.get('status') in ('success', 'unsupported') else 2
    if len(argv) < 1:
        print('Usage: pyc_decompiler_worker.py INPUT.pyc [OUTPUT.py]')
        return 1
    result = run_worker({'input_path': argv[0],
                         'output_path': argv[1] if len(argv) > 1 else None})
    print(json.dumps(_json_safe(result), ensure_ascii=True, indent=2))
    return 0 if result.get('status') in ('success', 'unsupported') else 2


if __name__ == '__main__':
    sys.exit(main())
