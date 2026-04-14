Get-ChildItem 'workflow\editavel\texto_utf8\*.TXT' | Sort-Object Name | ForEach-Object {
    $lines = (Get-Content $_.FullName).Count
    Write-Output "$($_.Name) : $lines lines"
}
