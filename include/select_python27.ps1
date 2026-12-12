$ErrorActionPreference = 'Stop'

try {
    Add-Type -AssemblyName System.Windows.Forms
    $projectRoot = Split-Path -Parent $PSScriptRoot
    $configDir = Join-Path $projectRoot 'wotdata\_system\config'
    $settingsPath = Join-Path $configDir 'settings.json'
    $pathFile = Join-Path $configDir 'python27_path.txt'

    if (-not (Test-Path $configDir)) {
        New-Item -ItemType Directory -Path $configDir -Force | Out-Null
    }

    $dialog = New-Object System.Windows.Forms.OpenFileDialog
    $dialog.Title = 'Select the Python 2.7 interpreter (python.exe)'
    $dialog.Filter = 'Python executable (python.exe)|python.exe|Executable files (*.exe)|*.exe|All files (*.*)|*.*'
    $dialog.CheckFileExists = $true
    $dialog.Multiselect = $false
    $dialog.InitialDirectory = 'C:\'

    if ($dialog.ShowDialog() -ne [System.Windows.Forms.DialogResult]::OK) {
        Write-Host 'Python selection cancelled.'
        exit 1
    }

    $selected = $dialog.FileName
    if ([System.IO.Path]::GetFileName($selected) -ine 'python.exe') {
        [System.Windows.Forms.MessageBox]::Show(
            'Select the actual python.exe interpreter.',
            'WoT API Browser',
            [System.Windows.Forms.MessageBoxButtons]::OK,
            [System.Windows.Forms.MessageBoxIcon]::Error) | Out-Null
        exit 1
    }

    & $selected -c "import sys; print(sys.executable); print(sys.version); sys.exit(0 if sys.version_info[:2] == (2, 7) else 2)"
    if ($LASTEXITCODE -ne 0) {
        [System.Windows.Forms.MessageBox]::Show(
            'The selected executable is not Python 2.7. Choose a Python 2.7 python.exe.',
            'WoT API Browser',
            [System.Windows.Forms.MessageBoxButtons]::OK,
            [System.Windows.Forms.MessageBoxIcon]::Error) | Out-Null
        exit 1
    }

    [System.IO.File]::WriteAllText(
        $pathFile, $selected, (New-Object System.Text.UTF8Encoding($false)))

    if (Test-Path $settingsPath) {
        $raw = [System.IO.File]::ReadAllText($settingsPath, [System.Text.Encoding]::UTF8)
        if ([string]::IsNullOrWhiteSpace($raw)) {
            $settings = @{}
        } else {
            $settings = $raw | ConvertFrom-Json
        }
    } else {
        $settings = @{}
    }

    if ($settings -is [System.Collections.IDictionary]) {
        $settings['python27_path'] = $selected
    } else {
        $settings | Add-Member -NotePropertyName python27_path -NotePropertyValue $selected -Force
    }

    $json = $settings | ConvertTo-Json -Depth 20
    [System.IO.File]::WriteAllText(
        $settingsPath, $json, (New-Object System.Text.UTF8Encoding($false)))

    Write-Host ('Saved Python 2.7 interpreter: ' + $selected)
    exit 0
}
catch {
    Write-Host ('Python configuration failed: ' + $_.Exception.Message)
    exit 1
}
