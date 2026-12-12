#Requires -Version 5.1
# 공개 정보만 사용한다. 설치 파일은 실행하거나 내려받지 않는다.
param([string]$Installer)
$ErrorActionPreference = 'Stop'

$site = 'https://geo-workbench-33r.pages.dev'
$api = 'https://api.github.com/repos/jsb3182/geo-workbench'
$main = Invoke-RestMethod -Uri "${api}-web/commits/main" -TimeoutSec 20
$revision = Invoke-RestMethod -Uri "$site/revision.txt?check=$($main.sha)" -TimeoutSec 20
if ($main.sha -notmatch '^[a-f0-9]{40}$' -or $revision.Trim() -ne $main.sha) {
    throw '운영 지도와 웹 저장소 main의 커밋이 다릅니다.'
}
$homePage = Invoke-WebRequest -UseBasicParsing -Uri "$site/" -TimeoutSec 20
$canonical = 'rel="canonical" href="' + $site + '/"'
if ($homePage.StatusCode -ne 200 -or !$homePage.Content.Contains($canonical) -or
    $homePage.Headers['X-Robots-Tag'] -match 'noindex') {
    throw '운영 첫 화면의 응답, 대표 주소와 색인 지시를 확인하세요.'
}
$robots = Invoke-RestMethod -Uri "$site/robots.txt" -TimeoutSec 20
$sitemap = Invoke-RestMethod -Uri "$site/sitemap.xml" -TimeoutSec 20
if (!$robots.Contains("Sitemap: $site/sitemap.xml") -or $sitemap.urlset.url.loc -notcontains "$site/") {
    throw '검색 로봇 안내와 사이트맵의 대표 주소가 일치하지 않습니다.'
}
Write-Output "운영 지도와 검색 문서 확인 $($main.sha)"

$release = Invoke-RestMethod -Uri "${api}-desktop/releases/latest" -TimeoutSec 20
if ($release.tag_name -notmatch '^v\d+\.\d+\.\d+$') { throw '릴리스 버전 형식을 확인하세요.' }
$name = "GeoWorkbench-$($release.tag_name.Substring(1)).exe"
$exe = $release.assets | Where-Object { $_.name -eq $name -and $_.state -eq 'uploaded' }
$sidecar = $release.assets | Where-Object { $_.name -eq "$name.sha256" -and $_.state -eq 'uploaded' }
if (!$exe -or !$sidecar -or $exe.digest -notmatch '^sha256:[a-f0-9]{64}$') {
    throw '공개된 Windows 실행 파일, 체크섬 파일과 SHA256 정보가 필요합니다.'
}
$checksumUrl = "https://github.com/jsb3182/geo-workbench-desktop/releases/download/$($release.tag_name)/$name.sha256"
$result = Invoke-WebRequest -UseBasicParsing -Uri $checksumUrl -TimeoutSec 20
$line = [Text.Encoding]::ASCII.GetString($result.RawContentStream.ToArray()).Trim()
$hash = $exe.digest.Substring(7)
if ($line -ne "$hash  $name") { throw '릴리스와 체크섬 파일의 SHA256이 다릅니다.' }
Write-Output "Windows 공개 체크섬 확인 $name"
if ($Installer) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $Installer).Hash -ne $hash) {
        throw '로컬 설치 파일과 공개 릴리스의 SHA256이 다릅니다.'
    }
    Write-Output '로컬 설치 파일 일치'
}
