# Fresh Windows RE environment setup
# Run as Administrator

$tools = @(
    "Ghidra",
    "x64dbg",
    "dnSpy",
    "CFF Explorer",
    "PEStudio",
    "Sysinternals Suite",
    "Python",
    "7-Zip",
    "HxD"
)

Write-Host "Installing chocolatey..."
Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
Invoke-Expression ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

foreach ($t in $tools) {
    choco install $t -y
}

Write-Host "Done. Restart your terminal."
