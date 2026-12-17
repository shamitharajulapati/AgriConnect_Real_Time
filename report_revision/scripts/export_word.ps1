param(
    [string]$Docx = 'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_Revised.docx',
    [string]$Pdf  = 'D:\AgriConnect_Real_Time\report_revision\AgriConnect_Project_Report_Revised.pdf'
)
$ErrorActionPreference = 'Stop'
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
$w.Options.UpdateFieldsAtPrint = $false
$doc = $w.Documents.Open($Docx)
$doc.Fields.Update() | Out-Null
foreach ($toc in $doc.TablesOfContents) { $toc.Update() | Out-Null }
$doc.Repaginate()
$doc.Save()
$doc.ExportAsFixedFormat($Pdf, 17)
$doc.Close($false)
$w.Quit()
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
Write-Output "exported $Pdf"
