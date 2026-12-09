$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path $PSScriptRoot -Parent
$deckPath = Join-Path $projectRoot 'report\MacroSignal_Presentation.pptx'
$renderPath = Join-Path $projectRoot 'tmp\powerpoint-render'
New-Item -ItemType Directory -Path $renderPath -Force | Out-Null
$powerPoint = New-Object -ComObject PowerPoint.Application
$presentation = $null
try {
    $presentation = $powerPoint.Presentations.Open($deckPath, $true, $false, $false)
    if ($presentation.Slides.Count -ne 10) { throw 'Unexpected slide count' }
    foreach ($slide in $presentation.Slides) {
        $file = Join-Path $renderPath ('slide-{0:D2}.png' -f $slide.SlideIndex)
        $slide.Export($file, 'PNG', 1600, 900)
    }
    $presentation.SaveAs((Join-Path $projectRoot 'report\MacroSignal_Slides.pdf'), 32)
    Write-Output 'PowerPoint opened all 10 slides and exported PNGs and PDF.'
} finally {
    if ($null -ne $presentation) { $presentation.Close() }
    if ($powerPoint.Presentations.Count -eq 0) { $powerPoint.Quit() }
}
